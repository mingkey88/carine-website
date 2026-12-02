#!/usr/bin/env python3
"""Turns the pop-up storybook clip into a scroll-scrubbed frame sequence for design 08.

    python3 previews/art/prep-pop.py previews/art/gen/15-popup-book.mp4

What it does, in order:
  1. Pulls frames out of the clip at 24 a second (small, for measuring; the kept ones again at full size).
  2. Measures the clip's flat background colour and divides every frame by it, so the background becomes
     white. On the page the frames are laid over the paper with "multiply", which puts the paper colour back.
     The join between film and page is then invisible even if the clip's cream is a shade off the site's.
  3. Crops every frame to the box the book ever occupies, so the book fills the picture.
  4. Finds where the book is still (a spread held open) and where it is moving (a page turning), keeps every
     moving frame and only a few of each hold, and writes the frames out at two sizes.
  5. Writes pop.json: the frame count, the scroll positions of each spread, and one still per spread.

Needs ffmpeg, numpy and Pillow.
"""
import json, math, shutil, subprocess, sys, tempfile
from pathlib import Path

import numpy as np
from PIL import Image

SRC = Path(sys.argv[1])
OUT = Path(__file__).resolve().parents[1] / 'kit' / 'pop'
FPS = 24
LOOK = 640                             # width used for measuring (colour, box, movement)
FULL = 1920                            # width the kept frames are cut from
SIZES = {'l': 1200, 's': 720}         # laptop and phone widths
QUALITY = {'l': 66, 's': 58}
STILL_BELOW = 0.2                      # average change per pixel under which a frame counts as still
HOLD_KEEP = 3                          # frames kept from each hold (first, middle, last)
STILL_W = 560

tmp = Path(tempfile.mkdtemp())
subprocess.run(['ffmpeg', '-v', 'error', '-i', str(SRC), '-vf', 'fps=%d,scale=%d:-2' % (FPS, LOOK), str(tmp / 'f%04d.png')], check=True)
files = sorted(tmp.glob('f*.png'))
frames = [np.asarray(Image.open(f).convert('RGB'), dtype=np.float32) for f in files]
H, W = frames[0].shape[:2]
print('frames', len(frames), 'size', W, 'x', H)

# 2. background colour: the median of the four corner patches over the whole clip
patches = []
for fr in frames[::6]:
    for ys, xs in ((slice(0, 12), slice(0, 12)), (slice(0, 12), slice(W - 12, W)), (slice(H - 12, H), slice(0, 12)), (slice(H - 12, H), slice(W - 12, W))):
        patches.append(fr[ys, xs].reshape(-1, 3))
bg = np.median(np.concatenate(patches), axis=0)
print('background rgb', [round(float(v), 1) for v in bg], 'hex #%02x%02x%02x' % tuple(int(round(v)) for v in bg))

# 3. the box the book ever occupies (anything clearly different from the background)
ever = np.zeros((H, W), dtype=bool)
for fr in frames:
    ever |= (np.abs(fr - bg).max(axis=2) > 26)
ys, xs = np.where(ever)
pad = 14
x0, x1 = max(0, xs.min() - pad), min(W, xs.max() + pad)
y0, y1 = max(0, ys.min() - pad), min(H, ys.max() + pad)
print('book box', x0, y0, x1, y1, '=', x1 - x0, 'x', y1 - y0, 'aspect %.3f' % ((x1 - x0) / (y1 - y0)))

# 4. motion between neighbouring frames, inside the box
small = [np.asarray(Image.fromarray(fr[y0:y1, x0:x1].astype(np.uint8)).resize((200, 140), Image.BILINEAR), dtype=np.float32) for fr in frames]
move = [0.0] + [float(np.abs(small[i] - small[i - 1]).mean()) for i in range(1, len(small))]
still = [m < STILL_BELOW for m in move]
# runs of stillness at least 0.75 s long are holds
runs, i = [], 0
while i < len(still):
    j = i
    while j < len(still) and still[j] == still[i]: j += 1
    runs.append([still[i], i, j - 1]); i = j
for r in runs:
    if r[0] and (r[2] - r[1] + 1) < FPS * 0.75: r[0] = False
merged = []
for r in runs:
    if merged and merged[-1][0] == r[0]: merged[-1][2] = r[2]
    else: merged.append(r)
holds = [(a, b) for s, a, b in merged if s]
print('holds (source frames):', holds)

keep, marks = [], []                   # marks: (kind, first kept index, last kept index)
for s, a, b in merged:
    first = len(keep)
    if s:
        picks = sorted(set([a, (a + b) // 2, b])) if b - a >= 2 else list(range(a, b + 1))
        keep += picks[:HOLD_KEEP]
    else:
        keep += list(range(a, b + 1))
    marks.append(('hold' if s else 'move', first, len(keep) - 1))
N = len(keep)
print('kept', N, 'of', len(frames))

# second pass: the same frames again at full size, cut to the book box, read one at a time
k = FULL / LOOK
X0, Y0 = int(x0 * k) // 2 * 2, int(y0 * k) // 2 * 2
BW, BH = int((x1 - x0) * k) // 2 * 2, int((y1 - y0) * k) // 2 * 2
big = tmp / 'big'; big.mkdir()
subprocess.run(['ffmpeg', '-v', 'error', '-i', str(SRC), '-vf', 'fps=%d,scale=%d:-2,crop=%d:%d:%d:%d' % (FPS, FULL, BW, BH, X0, Y0), str(big / 'f%04d.png')], check=True)
def cut(src):
    return np.asarray(Image.open(big / ('f%04d.png' % (src + 1))).convert('RGB'), dtype=np.float32)

def level(fr):
    out = np.clip(fr / bg * 255.0, 0, 255)
    return Image.fromarray(out.astype(np.uint8))

if OUT.exists(): shutil.rmtree(OUT)
total = {}
for key, w in SIZES.items():
    d = OUT / key; d.mkdir(parents=True)
    h = int(round(w * BH / BW / 2) * 2)
    size = 0
    for n, src in enumerate(keep):
        im = level(cut(src)).resize((w, h), Image.LANCZOS)
        p = d / ('%03d.webp' % n); im.save(p, 'WEBP', quality=QUALITY[key], method=6); size += p.stat().st_size
    total[key] = size
    print(key, w, 'x', h, '%.2f MB' % (size / 1e6), 'avg %.1f KB' % (size / N / 1e3))

# one still per hold, for the page without motion
stills = []
hold_marks = [m for m in marks if m[0] == 'hold']
for n, (_, a, b) in enumerate(hold_marks):
    src = keep[(a + b) // 2]
    im = level(cut(src))
    im = im.resize((STILL_W, int(round(STILL_W * im.height / im.width))), Image.LANCZOS)
    p = OUT / ('still-%d.webp' % n); im.save(p, 'WEBP', quality=72, method=6); stills.append(p.name)

meta = {'frames': N, 'box': [X0, Y0, X0 + BW, Y0 + BH], 'aspect': round(BW / BH, 4), 'width': SIZES,
        'height': {key: int(round(w * BH / BW / 2) * 2) for key, w in SIZES.items()},
        'background': '#%02x%02x%02x' % tuple(int(round(v)) for v in bg),
        'marks': [[k, a, b] for k, a, b in marks], 'stills': stills, 'bytes': total, 'source': SRC.name, 'fps': FPS}
(OUT / 'pop.json').write_text(json.dumps(meta, indent=1))
print(json.dumps(meta['marks']))
shutil.rmtree(tmp)
