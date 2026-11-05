"""Analyze actual Xiangsu VESDK videos; no resizing, cropping, recoloring or AI images."""
from pathlib import Path
import hashlib
import json
import cv2
import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE = ROOT / 'docs/evidence/render-chain-diagnostic-20261105'
RENDERS = EVIDENCE / 'renders'


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def difference(a, b):
    signed = b.astype(np.float32) - a.astype(np.float32)
    delta = np.abs(signed)
    return {
        'mean_absolute_RGB_DN': float(delta.mean()),
        'p99_absolute_channel_DN': float(np.percentile(delta, 99)),
        'max_absolute_channel_DN': float(delta.max()),
        'pixels_any_channel_changed_pct': float(np.any(delta > 0, axis=2).mean() * 100),
        'pixels_any_channel_over_2DN_pct': float(np.any(delta > 2, axis=2).mean() * 100),
        'signed_encoded_luma_change_DN': float(np.dot(signed.mean(axis=(0, 1)), [0.2126, 0.7152, 0.0722])),
    }


def temporal_metrics():
    results = []
    for name in ('08_frozen_control', '09_dynamic_grain', '10_dynamic_no_grain'):
        cap = cv2.VideoCapture(str(RENDERS / (name + '.mp4')))
        fps = cap.get(cv2.CAP_PROP_FPS)
        hashes, pairs = set(), []
        previous = sum_values = sum_squares = None
        count = 0
        while True:
            ok, bgr = cap.read()
            if not ok:
                break
            rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
            hashes.add(hashlib.sha256(rgb.tobytes()).digest())
            values = rgb.astype(np.float32)
            if count >= 10:
                if sum_values is None:
                    sum_values = np.zeros_like(values)
                    sum_squares = np.zeros_like(values)
                sum_values += values
                sum_squares += values * values
                if previous is not None:
                    pairs.append(float(np.abs(values - previous).mean()))
                previous = values
            count += 1
        cap.release()
        used = count - 10
        variance = np.maximum(sum_squares / used - (sum_values / used) ** 2, 0)
        results.append({'case': name, 'frames': count, 'stream_fps_metadata': fps,
                        'unique_decoded_frames': len(hashes),
                        'adjacent_frame_MAE_DN_mean': float(np.mean(pairs)),
                        'adjacent_frame_MAE_DN_min': float(np.min(pairs)),
                        'adjacent_frame_MAE_DN_max': float(np.max(pairs)),
                        'temporal_std_DN_global_rms': float(np.sqrt(variance.mean())),
                        'adjacent_frame_MAE_DN': pairs, 'skip_first_frames': 10,
                        'not_a_GPU_or_phone_FPS_test': True})
    return results


def main():
    frames = {}
    files = []
    for path in sorted(RENDERS.glob('*.mp4')):
        cap = cv2.VideoCapture(str(path))
        count = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
        fps = float(cap.get(cv2.CAP_PROP_FPS))
        index = 25
        assert count > index, path
        cap.set(cv2.CAP_PROP_POS_FRAMES, index)
        ok, bgr = cap.read()
        cap.release()
        assert ok, path
        rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
        assert rgb.shape == (1920, 1080, 3), (path, rgb.shape)
        png = path.with_suffix('.png')
        if png.exists():
            assert np.array_equal(np.asarray(Image.open(png).convert('RGB')), rgb), png
        else:
            Image.fromarray(rgb).save(png)
        frames[path.stem] = rgb
        files.append({'video': path.relative_to(ROOT).as_posix(), 'png': png.relative_to(ROOT).as_posix(),
                      'video_sha256': sha(path), 'png_sha256': sha(png), 'video_bytes': path.stat().st_size,
                      'png_bytes': png.stat().st_size, 'dimensions': [1080, 1920], 'decoded_frame_zero_based': index,
                      'frame_count': count, 'stream_fps_metadata': fps, 'fps_is_not_GPU_performance': True})
    pairs = [
        ('bypass_repeat_floor', '00_hard_bypass', '00_hard_bypass_repeat'),
        ('normal_vs_bypass', '00_hard_bypass', '01_full_native'),
        ('probe_readonly_vs_native', '01_full_native', '01_full_probe_readonly'),
        ('boost_vs_normal', '01_full_native', '02_boost'),
        ('boost_vs_bypass', '00_hard_bypass', '02_boost'),
        ('color_tone_marginal', '01_full_native', '03_no_color'),
        ('grain_marginal', '01_full_native', '04_no_grain'),
        ('bloom_marginal', '01_full_native', '05_no_bloom'),
        ('halation_marginal', '01_full_native', '06_no_halation'),
        ('master_off_vs_bypass', '00_hard_bypass', '07_master_off'),
    ]
    metrics = {name: {'a': a, 'b': b, **difference(frames[a], frames[b])} for name, a, b in pairs}
    for name, keys in [
        ('comparison_threeway_native.png', ['00_hard_bypass', '01_full_native', '02_boost']),
        ('comparison_modules_native.png', ['01_full_native', '03_no_color', '04_no_grain', '05_no_bloom', '06_no_halation']),
    ]:
        canvas = Image.new('RGB', (1080 * len(keys), 1920))
        for i, key in enumerate(keys):
            canvas.paste(Image.fromarray(frames[key]), (1080 * i, 0))
        target = RENDERS / name
        if target.exists():
            assert np.array_equal(np.asarray(Image.open(target)), np.asarray(canvas)), target
        else:
            canvas.save(target)
    limitations = [
        'PNG decoded from lossy native VESDK MP4; no uncompressed GPU readback.',
        'All static comparisons use the same fixed photographic source and frozen grain clock 0.',
        'No rescale, crop, recoloring, AI generation, or extra video encoding.',
        'Marginal module differences include codec effects and interactions and are not additive.',
        'Numerical differences measure effect contribution, not film fidelity or visual acceptance.',
        'Stream frame-rate metadata is not real GPU frame rate or phone performance.',
    ]
    result = {'files': files, 'metrics': metrics, 'limitations': limitations,
              'threeway_order': ['hard bypass', 'native C1 all on', 'temporary diagnostic boost'],
              'modules_order': ['all on', 'no color/tone', 'no grain', 'no Bloom', 'no Halation']}
    (EVIDENCE / 'image-metrics-and-manifest.json').write_text(json.dumps(result, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
    temporal = temporal_metrics()
    (EVIDENCE / 'temporal-metrics.json').write_text(json.dumps(temporal, ensure_ascii=False, indent=2) + '\n', encoding='utf8')
    print(json.dumps({k: round(v['mean_absolute_RGB_DN'], 5) for k, v in metrics.items()}, ensure_ascii=False))


if __name__ == '__main__':
    main()
