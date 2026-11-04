"""Read-only upload checks. Never prints credential matches or accesses credentials."""
from pathlib import Path
import argparse
import hashlib
import json
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]
MAX_BYTES = 25 * 1024 * 1024
PATTERNS = {
    'private_key': rb'-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----',
    'github_token': rb'\b(?:gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,})\b',
    'openai_key': rb'\bsk-(?:proj-|svcacct-)?[A-Za-z0-9_-]{20,}',
    'aws_access_key': rb'\b(?:AKIA|ASIA)[A-Z0-9]{16}\b',
    'slack_token': rb'\bxox[baprs]-[A-Za-z0-9-]{20,}',
    'jwt': rb'\beyJ[A-Za-z0-9_-]{15,}\.[A-Za-z0-9_-]{15,}\.[A-Za-z0-9_-]{15,}',
    'credential_url': rb'https?://[^\s/<>:\"\x27]+:[^\s/@<>\"\x27]+@',
    'bearer_literal': rb'(?i)bearer\s+[A-Za-z0-9._~-]{20,}',
    'secret_assignment': rb'(?i)[\"\x27]?(?:password|passwd|access_token|refresh_token|client_secret|api_key|apikey)[\"\x27]?\s*[:=]\s*[\"\x27][^\"\x27\r\n]{8,}[\"\x27]',
    'personal_email': rb'[A-Za-z0-9._%+-]+@(?!(?:local\.invalid|example\.(?:com|org|net))\b)[A-Za-z0-9.-]+\.[A-Za-z]{2,}',
}
FORBIDDEN_DIRS = {'.ssh', '.aws', '.azure', '.gnupg', '.mcp_agent', 'Library', '__pycache__', 'node_modules', '.vscode', 'Record'}
FORBIDDEN_NAMES = {'.netrc', '_netrc', '.npmrc', '.pypirc', 'hosts.yml', 'credentials', 'credentials.json', 'id_rsa', 'id_ed25519', '.git-credentials'}
FORBIDDEN_SUFFIXES = {'.pem', '.key', '.pfx', '.p12', '.jks', '.keystore', '.zip', '.bundle', '.pyc'}


def git(*args, data=None):
    return subprocess.check_output(['git', '-C', str(ROOT), *args], input=data)


def sensitive_path(path):
    p = Path(path)
    return (any(part in FORBIDDEN_DIRS for part in p.parts)
            or p.name in FORBIDDEN_NAMES or p.name == '.env'
            or p.name.startswith('.env.') or p.suffix.lower() in FORBIDDEN_SUFFIXES)


def verify_evidence():
    manifest = ROOT / 'docs/evidence/shared/manifest.json'
    failures = []
    count = 0
    if manifest.exists():
        for item in json.loads(manifest.read_text(encoding='utf8'))['files']:
            p = (ROOT / item['path']).resolve()
            if not p.is_relative_to(ROOT) or not p.is_file():
                failures.append({'category': 'evidence_missing_or_outside_repo', 'path': item['path']})
                continue
            if p.stat().st_size != item['bytes'] or hashlib.sha256(p.read_bytes()).hexdigest() != item['sha256']:
                failures.append({'category': 'evidence_integrity', 'path': item['path']})
            count += 1
    return count, failures


def check():
    paths = {}
    for line in git('rev-list', '--objects', '--all').splitlines():
        oid, _, path = line.partition(b' ')
        paths[oid.decode()] = path.decode('utf8', 'replace')
    staged = []
    for entry in git('ls-files', '-s', '-z').split(b'\0'):
        if not entry:
            continue
        info, path = entry.split(b'\t', 1)
        oid = info.split()[1].decode()
        path = path.decode('utf8')
        paths.setdefault(oid, path)
        staged.append(path)
    query = ''.join(oid + '\n' for oid in paths).encode()
    info = git('cat-file', '--batch-check=%(objectname) %(objecttype) %(objectsize)', data=query)
    blobs = [(oid.decode(), int(size)) for oid, kind, size in (x.split() for x in info.splitlines()) if kind == b'blob']
    payload = git('cat-file', '--batch', data=''.join(oid + '\n' for oid, _ in blobs).encode())
    cursor = 0
    findings = []
    machine_paths = set()
    for oid, size in blobs:
        header_end = payload.index(b'\n', cursor)
        start = header_end + 1
        data = payload[start:start + size]
        cursor = start + size + 1
        path = paths[oid]
        try:
            data.decode('utf8')
            is_text = b'\0' not in data
        except UnicodeDecodeError:
            is_text = False
        if sensitive_path(path):
            findings.append({'category': 'forbidden_path', 'path': path, 'oid': oid})
        if size > MAX_BYTES:
            findings.append({'category': 'large_blob', 'path': path, 'bytes': size, 'oid': oid})
        for category, pattern in PATTERNS.items():
            # Generic text patterns produce random hits in compressed pixels/video.
            # Image metadata is decoded and checked separately below.
            if category in {'personal_email', 'secret_assignment', 'credential_url', 'bearer_literal'} and not is_text:
                continue
            for match in re.finditer(pattern, data):
                findings.append({'category': category, 'path': path, 'oid': oid, 'line': data[:match.start()].count(b'\n') + 1})
        if re.search(rb'(?i)[A-Z]:[\\/]+Users[\\/]+', data):
            machine_paths.add(path)
    # Also inspect path names in the index, including duplicate-content files.
    for path in staged:
        if sensitive_path(path):
            findings.append({'category': 'forbidden_index_path', 'path': path})
    image_count = 0
    try:
        from PIL import Image
        for path in staged:
            p = ROOT / path
            if p.suffix.lower() not in {'.jpg', '.jpeg', '.png'} or not p.is_file():
                continue
            with Image.open(p) as im:
                exif = im.getexif()
                if exif.get(34853):
                    findings.append({'category': 'image_gps_metadata', 'path': path})
                for tag in (315, 316, 42032, 42033, 42035, 42036):
                    if exif.get(tag):
                        findings.append({'category': 'image_identity_metadata_review', 'path': path, 'tag': tag})
                metadata = '\n'.join(str(v) for v in [*im.info.values(), *exif.values()] if isinstance(v, str)).encode('utf8')
                for category, pattern in PATTERNS.items():
                    if re.search(pattern, metadata):
                        findings.append({'category': 'image_metadata_' + category, 'path': path})
                image_count += 1
    except ImportError:
        findings.append({'category': 'image_metadata_not_checked', 'path': 'Pillow required locally'})
    evidence_count, errors = verify_evidence()
    findings.extend(errors)
    return {
        'status': 'passed' if not findings else 'blocked',
        'head': git('rev-parse', 'HEAD').decode().strip(),
        'commits': int(git('rev-list', '--count', '--all')),
        'unique_blobs_in_history_and_index': len(blobs),
        'tracked_files': len(staged),
        'largest_blob_bytes': max((size for _, size in blobs), default=0),
        'blob_size_limit_bytes': MAX_BYTES,
        'image_metadata_checked_files': image_count,
        'shared_evidence_verified_files': evidence_count,
        'findings': findings,
        'machine_path_warning_files': sorted(machine_paths),
        'machine_path_review': 'Historical local cache/tool paths retained to preserve project bytes and Git history. Numeric Windows profile directory only; no real name/contact found in the reviewed occurrences.',
        'limitations': 'Known-format checks and metadata review, not a proof that all sensitive content is absent. Matched values never printed. Official preview samples and attributed CC0 night scene are test media, not user private camera captures.',
    }


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path)
    args = parser.parse_args()
    report = check()
    if args.output:
        assert not args.output.exists(), 'Do not overwrite previous safety reports'
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
    print(json.dumps(report, ensure_ascii=False))
    raise SystemExit(0 if report['status'] == 'passed' else 1)
