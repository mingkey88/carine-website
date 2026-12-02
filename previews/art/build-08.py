#!/usr/bin/env python3
"""Builds design 08 (previews/08-popup.html) from design 06.

Only the second section changes: the CSS 3D photo album is replaced by a paper pop-up book, a short film
that the scroll plays forwards and backwards. Everything else is design 06, untouched.

    python3 previews/art/prep-pop.py previews/art/gen/15-popup-book.mp4   # frames + kit/pop/pop.json
    python3 previews/art/build-08.py                                      # writes previews/08-popup.html
"""
import json, re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
src = (ROOT / '06-album.html').read_text(encoding='utf-8')
meta = json.loads((ROOT / 'kit' / 'pop' / 'pop.json').read_text())

CAPTIONS = ['the keys', 'the day you said yes', 'first steps', 'graduation day', 'a slow Tuesday, much later']

# --- where each spread sits in the scroll ------------------------------------------------------------------
# The film is a run of "hold" and "move" stretches. The first hold is the closed cover; each later hold is a
# spread standing open. Scroll gives a hold a fixed share and each page-turn a fixed share, so every spread
# gets the same reading time however long the clip lingered on it.
marks = meta['marks']
holds = [m for m in marks if m[0] == 'hold']
assert len(holds) >= len(CAPTIONS) + 1, 'expected a cover hold and five spread holds, found %d holds' % len(holds)
P0, P1 = 0.03, 0.97
units = sum(1.0 if k == 'hold' else 1.25 for k, a, b in marks)
keys, p, spans = [], P0, []
for k, a, b in marks:
    w = (1.0 if k == 'hold' else 1.25) / units * (P1 - P0)
    keys.append([round(p, 4), a]); keys.append([round(p + w, 4), b])
    if k == 'hold': spans.append([round(p, 4), round(p + w, 4)])
    p += w
# a caption shows from a little before its spread settles until the next page starts to lift
caps = [[round(spans[i + 1][0] - 0.012, 4), round(spans[i + 1][1] + 0.006, 4)] for i in range(len(CAPTIONS))]
caps[-1][1] = 2

W_L, H_L = meta['width']['l'], meta['height']['l']
aspect = '%d / %d' % (W_L, H_L)

# --- markup ------------------------------------------------------------------------------------------------
a = src.index('  <section class="beat pages" id="pages"')
b = src.index('  <!-- 3. Into focus')
lis = '\n'.join(
    '            <li><figure><img loading="lazy" decoding="async" src="kit/pop/%s" alt="" width="560" height="%d"><figcaption>%s</figcaption></figure></li>'
    % (meta['stills'][i + 1], round(560 * H_L / W_L), c) for i, c in enumerate(CAPTIONS))
section = '''  <section class="beat pop" id="pages" data-beat="pages" style="--len: 5.4" data-chapter="The pages still to fill">
    <div class="stage">
      <div class="stage__in">
        <div class="pop__words">
          <p class="kick">the pages still to fill</p>
          <p class="lede words s1">As life changes, so do the roles and responsibilities we carry.</p>
          <p class="lede words s2">And with them can come different financial priorities.</p>
        </div>
        <div class="pop__book">
          <canvas class="pop__film" width="%d" height="%d" aria-hidden="true"></canvas>
          <ol class="pop__list">
%s
          </ol>
        </div>
      </div>
      <p class="cue note" aria-hidden="true">keep scrolling ↓</p>
    </div>
  </section>

''' % (W_L, H_L, lis)
out = src[:a] + section + src[b:]

# --- styles ------------------------------------------------------------------------------------------------
css_anchor = '.motion .s2.is-in { opacity: 1; transform: none; }\n'
assert out.count(css_anchor) == 1
css = '''
/* 2 (design 08). A paper pop-up book. The film is a run of still frames drawn to a canvas; the scroll picks
   the frame. Frames have a white background and sit on the page with "multiply", so the paper shows through. */
.pop .stage__in { display: grid; grid-template-columns: minmax(0, .72fr) minmax(0, 1.28fr); gap: clamp(20px, 3vw, 48px); align-items: center; }
/* "multiply" only mixes with what is painted inside the same layer group, and .stage__in is its own group,
   so the paper has to be painted here as well, straight behind the frames. */
.pop__book { position: relative; justify-self: center; width: 100%; background: var(--paper) var(--grain); }
.pop__film { display: none; }
.pop__list { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 18px 16px; list-style: none; margin: 0; padding: 0; }
.pop__list figure { margin: 0; }
.pop__list img { display: block; width: 100%; height: auto; aspect-ratio: __ASPECT__; mix-blend-mode: multiply; }
.pop__list figcaption { margin-top: 2px; font: 400 clamp(.9rem, .6rem + .6vw, 1.1rem)/1.2 var(--f-hand); color: var(--ink-soft); text-align: center; }
.motion .pop__book { width: min(100%, calc((100vh - var(--hud) - 150px) * __RATIO__)); width: min(100%, calc((100svh - var(--hud) - 150px) * __RATIO__)); }
.motion .pop__film { display: block; width: 100%; height: auto; aspect-ratio: __ASPECT__; mix-blend-mode: multiply; }
.motion .pop__list { display: block; position: relative; height: 2.6em; margin-top: 4px; }
.motion .pop__list li { position: absolute; inset: 0; display: grid; place-items: center; opacity: 0; transform: translateY(8px); transition: opacity .45s ease, transform .45s var(--ease); }
.motion .pop__list li.is-on { opacity: 1; transform: none; }
.motion .pop__list img { display: none; }
.motion .pop__list figcaption { margin: 0; font-size: clamp(1.15rem, .8rem + 1vw, 1.6rem); color: var(--ink); }
@media (max-width: 900px) {
  .pop .stage__in { grid-template-columns: 1fr; align-content: start; gap: 14px; }
  .motion .pop .stage__in { align-content: center; }
  .pop__list { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 14px 12px; }
  .motion .pop__book { width: min(100%, 560px, calc((100svh - var(--hud) - 330px) * __RATIO__)); }
}
'''.replace('__ASPECT__', aspect).replace('__RATIO__', '%.4f' % (W_L / H_L))
out = out.replace(css_anchor, css_anchor + css)

# --- script ------------------------------------------------------------------------------------------------
ja = out.index('  /* 2. The pages still to fill: her two lines brighten;')
jb = out.index('  })();', ja) + len('  })();\n')
js = '''  /* 2 (design 08). The pages still to fill: a pop-up book. Scroll position picks the frame of the film. ---- */
  (function () {
    var b = $('#pages'), s1 = $('.s1', b), s2 = $('.s2', b), caps = $$('.pop__list li', b);
    var canvas = $('.pop__film', b), ctx = canvas.getContext('2d');
    var N = __N__, KEYS = __KEYS__, CAPS = __CAPS__;
    var phone = matchMedia('(max-width: 900px)').matches, dir = phone ? 'kit/pop/s/' : 'kit/pop/l/';
    if (phone) { canvas.width = __W_S__; canvas.height = __H_S__; }
    var frames = [], want = 0, shown = -1, started = false;
    // Scroll progress (0 to 1) to a frame number, by straight lines between the key points.
    function frameAt(p) {
      if (p <= KEYS[0][0]) return KEYS[0][1];
      for (var i = 1; i < KEYS.length; i++) if (p <= KEYS[i][0]) {
        var a = KEYS[i - 1], z = KEYS[i], t = z[0] === a[0] ? 1 : (p - a[0]) / (z[0] - a[0]);
        return Math.round(a[1] + (z[1] - a[1]) * t);
      }
      return KEYS[KEYS.length - 1][1];
    }
    // Draw the wanted frame, or the nearest one that has arrived.
    function draw() {
      var i = want, d = 0;
      while (d < N && !frames[i]) { d++; i = frames[want - d] ? want - d : (frames[want + d] ? want + d : -1); if (i < 0) i = want; }
      if (!frames[i] || i === shown) return;
      ctx.clearRect(0, 0, canvas.width, canvas.height); ctx.drawImage(frames[i], 0, 0, canvas.width, canvas.height); shown = i;
    }
    function load(i) {
      if (frames[i] !== undefined) return; frames[i] = null;
      var im = new Image(); im.decoding = 'async';
      im.onload = function () { frames[i] = im; draw(); };
      im.src = dir + ('00' + i).slice(-3) + '.webp';
    }
    // Fetch a coarse pass first (every 8th frame) so there is always something close to show, then fill in.
    function start() {
      if (started) return; started = true;
      [8, 4, 2, 1].forEach(function (step) { for (var i = 0; i < N; i += step) load(i); });
    }
    handlers.pages = function (p) {
      s1.style.setProperty('--k', ramp(p, .02, .2));
      s2.style.setProperty('--k', ramp(p, .3, .5));
      s2.classList.toggle('is-in', p > .28);
      want = frameAt(p); draw();
      caps.forEach(function (li, i) { li.classList.toggle('is-on', p >= CAPS[i][0] && p < CAPS[i][1]); });
    };
    if (motion) {
      // The book sits just under the cover, so wait until the cover's own pictures have finished loading.
      var go = function () { if (document.readyState === 'complete') start(); else addEventListener('load', start, { once: true }); };
      new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) go(); }); }, { rootMargin: '150% 0px' }).observe(b);
    }
  })();
'''.replace('__N__', str(meta['frames'])).replace('__KEYS__', json.dumps(keys)).replace('__CAPS__', json.dumps(caps)).replace('__H_S__', str(meta['height']['s'])).replace('__W_S__', str(meta['width']['s']))
out = out[:ja] + js + out[jb:]

# --- labels ------------------------------------------------------------------------------------------------
out = out.replace('Design preview 06 · Album, the site told as an album of memories still to be made. Mock-up for Carine Zheng.',
                  'Design preview 08 · Pop-up album: design 06 with a paper pop-up book in the second section. Mock-up for Carine Zheng.')
out = out.replace('Design preview 06 · not live', 'Design preview 08 · not live')
(ROOT / '08-popup.html').write_text(out, encoding='utf-8')
print('wrote 08-popup.html', len(out), 'bytes; frames', meta['frames'], 'keys', keys, 'caps', caps)
