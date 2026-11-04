"""Local records and byte-preserving audit export. No engine calls, network or image processing."""
from pathlib import Path
import argparse, hashlib, json, re, subprocess, zipfile
from datetime import datetime, timezone, timedelta

ROOT=Path(__file__).resolve().parents[1]
RECORDS=ROOT/'docs/records/tasks'
STATE=ROOT/'docs/records/current.json'
CORE=['PROJECT_MASTER.md','PROJECT_STATUS.md','CHANGELOG.md']
STATUSES={'已实际验证','仅代码实现','尚未验证','存在问题'}
EXCLUDE={'.git','.mcp_agent','Library','Cache','Temp','__pycache__','.vscode'}
def now(): return datetime.now(timezone(timedelta(hours=8))).isoformat(timespec='seconds')
def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
def write_json(path,obj):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(obj,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
def resolve(value):
    p=Path(value)
    return p if p.is_absolute() else ROOT/p
def git(*args):
    r=subprocess.run(['git','-C',str(ROOT),*args],capture_output=True,text=True,encoding='utf8',errors='replace')
    return {'exit_code':r.returncode,'stdout':r.stdout,'stderr':r.stderr}
def validate(record):
    assert re.fullmatch(r'[A-Za-z0-9_.-]+',record['task_id']), 'Invalid task_id'
    for key in ['date','summary','scope','product_version','product_state','changes','verification','parameters','pipeline','issues','next_actions','audit_sources']:
        assert key in record,key
    for v in record['verification']:
        assert v['status'] in STATUSES,v
        assert v.get('kind') and v.get('claim'),v
        if v['status']=='已实际验证': assert v.get('evidence'), 'Verified statements need file evidence'
        for path in v.get('evidence',[]): assert resolve(path).is_file(),path
    for change in record['changes']:
        for key in ['file','change','reason','test_result']: assert change.get(key),key
    for source in record['audit_sources']:
        assert resolve(source['path']).exists(),source['path']
        assert re.fullmatch(r'[A-Za-z0-9_./-]+',source['archive_prefix']) and '..' not in source['archive_prefix'],source
def lines_list(values): return '\n'.join('- '+str(v) for v in values) or '- 无新增记录。'
def render(record):
    sync=f"同步任务：{record['task_id']} · {record['date']}（Asia/Singapore）"
    master=(ROOT/'docs/MASTER_BASE.md').read_text(encoding='utf8').rstrip()+'\n\n## 当前实现快照\n\n'+sync+'\n\n'
    master+=f"实现版本：{record['product_version']}。{record['product_state']}\n\n"
    master+='执行顺序：\n\n'+lines_list(record['pipeline'])+'\n\n'
    master+='参数事实：\n\n'+lines_list(record['parameters'])+'\n'
    status='# 《1998年的夏天》项目状态\n\n'+sync+'\n\n'
    status+=f"当前版本：{record['product_version']}\n\n当前状态：{record['product_state']}\n\n本次范围：{record['scope']}\n\n"
    for tag in ['已实际验证','仅代码实现','尚未验证','存在问题']:
        status+='## '+tag+'\n\n'
        status+=lines_list([f"[{v['kind']}] {v['claim']}"+('；证据：'+', '.join(v['evidence']) if v.get('evidence') else '') for v in record['verification'] if v['status']==tag])+'\n\n'
    status+='## 未解决问题\n\n'+lines_list(record['issues'])+'\n\n## 下一步与优先级\n\n'+lines_list(record['next_actions'])+'\n\n'
    status+='## 同步与审计\n\n本地任务日志：`docs/records/tasks/`。原始事实及媒体索引见本条任务的evidence和audit_sources。审计索引：`docs/audits/`。Git保存磁盘文件，不代表像塑未保存场景已落盘。\n'
    histories=json.loads((ROOT/'docs/records/history.json').read_text(encoding='utf8'))
    entries=[]
    for p in sorted(RECORDS.glob('*.json')):
        entries.append(json.loads(p.read_text(encoding='utf8')))
    if not any(x['task_id']==record['task_id'] for x in entries): entries.append(record)
    entries.sort(key=lambda x:(x.get('recorded_at',x.get('date','')),x['task_id']))
    log='# 《1998年的夏天》变更记录\n\n'+sync+'\n\n编译、运行、视觉观察和用户验收分开记录；历史回填不视为本轮重测。\n\n'
    for item in reversed(entries):
        log+=f"## {item['date']} · {item['task_id']}\n\n{item['summary']}\n\n版本：{item['product_version']}；{item.get('version_change','无新产品版本号')}。\n\n"
        for c in item['changes']:
            log+=f"- `{c['file']}`：{c['change']}；原因：{c['reason']}；测试：{c['test_result']}。\n"
        log+='\n'
    log+='## 历史回填\n\n'
    for h in histories:
        log+=f"### {h['version']}\n\n{h['summary']}\n\n"+lines_list(h['details'])+'\n\n'
    return dict(zip(CORE,[master,status,log]))
def publish(path):
    record=json.loads(path.read_text(encoding='utf8'))
    validate(record);target=RECORDS/(record['task_id']+'.json')
    assert not target.exists(), 'Task records are immutable; use a new task_id for corrections'
    evidence=sorted(set(x for v in record['verification'] for x in v.get('evidence',[])))
    record['evidence_sha256']={x:digest(resolve(x)) for x in evidence}
    record['recorded_at']=now()
    payloads=render(record)
    # Only records and Markdown files are written. No source or scene file is touched.
    write_json(target,record);write_json(STATE,record)
    for name,content in payloads.items(): (ROOT/name).write_text(content,encoding='utf8')
    print(json.dumps({'task_id':record['task_id'],'updated':CORE},ensure_ascii=False))
def check():
    record=json.loads(STATE.read_text(encoding='utf8'));validate(record)
    for name,expected in render(record).items():
        assert (ROOT/name).read_text(encoding='utf8')==expected, name+' is out of sync'
    for path,expected in record.get('evidence_sha256',{}).items():
        assert digest(resolve(path))==expected,'Evidence changed without a new task record: '+path
    print(json.dumps({'status':'passed','task_id':record['task_id'],'core_documents':3},ensure_ascii=False))
def audit(output):
    check();record=json.loads(STATE.read_text(encoding='utf8'))
    assert output.suffix.lower()=='.zip' and not output.exists(), 'Use a new ZIP filename'
    files={}
    for p in ROOT.rglob('*'):
        rel=p.relative_to(ROOT)
        if p.is_file() and not any(x in EXCLUDE for x in rel.parts) and p.suffix.lower() not in {'.zip','.bundle','.pyc','.pem','.key'} and not p.name.startswith('.env'):
            files['Project/'+rel.as_posix()]=p
    for source in record['audit_sources']:
        p=resolve(source['path']);prefix=source['archive_prefix'].rstrip('/')
        if p.is_file(): files[prefix+'/'+p.name]=p
        else:
            for x in p.rglob('*'):
                if x.is_file() and not any(y in EXCLUDE for y in x.relative_to(p).parts):
                    files[prefix+'/'+x.relative_to(p).as_posix()]=x
    git_info={'head':git('rev-parse','HEAD'),'status':git('status','--short'),'remotes':git('remote','-v'),'log':git('log','-8','--oneline')}
    manifest=[];output.parent.mkdir(parents=True,exist_ok=True)
    with zipfile.ZipFile(output,'x',compression=zipfile.ZIP_STORED) as z:
        for name,p in sorted(files.items()):
            data=p.read_bytes();h=hashlib.sha256(data).hexdigest()
            z.writestr(name,data)
            assert digest(p)==h,'Source changed while reading: '+str(p)
            manifest.append({'entry':name,'source_path':str(p),'bytes':len(data),'sha256':h})
        z.writestr('AUDIT_MANIFEST.json',json.dumps({'task_id':record['task_id'],'created_at':now(),'files':manifest,'git':git_info,'no_image_reencoding':True,'warning':record['product_state']},ensure_ascii=False,indent=2))
        patch=git('diff','--binary','HEAD')
        z.writestr('WORKTREE_VS_HEAD.diff',patch['stdout'])
    with zipfile.ZipFile(output) as z:
        assert z.testzip() is None
        for x in manifest: assert hashlib.sha256(z.read(x['entry'])).hexdigest()==x['sha256']
    receipt={'path':str(output),'sha256':digest(output),'bytes':output.stat().st_size,'entries':len(manifest)+2,'created_at':now(),'source_commit':git_info['head']['stdout'].strip(),'task_id':record['task_id']}
    receipt_path=ROOT/'docs/audits'/(output.stem+'.json')
    assert not receipt_path.exists();write_json(receipt_path,receipt)
    output.with_suffix(output.suffix+'.sha256').write_text(receipt['sha256']+'  '+output.name+'\n',encoding='ascii')
    print(json.dumps(receipt,ensure_ascii=False))
def main():
    parser=argparse.ArgumentParser(description=__doc__);s=parser.add_subparsers(dest='command',required=True)
    p=s.add_parser('record');p.add_argument('json_file',type=Path)
    s.add_parser('check')
    p=s.add_parser('audit');p.add_argument('--output',required=True,type=Path)
    args=parser.parse_args()
    if args.command=='record': publish(args.json_file)
    elif args.command=='check': check()
    else: audit(args.output)
if __name__=='__main__': main()
