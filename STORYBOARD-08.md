# Design 08: pop-up album (trial)

`previews/08-popup.html`, built 2 Dec 2026. It is design 06 with **one** section changed, to try a look MJ
found in Dreamina's Motion Studio ("Pop-Up Storybook"). Design 06 is the version with Carine for sign-off and
is not touched. If this idea is kept, it has to go to her as a change (checklist tab 1, row 2, and tab 3).

## What changed

| | Design 06 | Design 08 |
| --- | --- | --- |
| Section 2, "the pages still to fill" | A photo album drawn in CSS 3D. The cover swings open and five watercolour prints are placed on its pages. | A paper pop-up book, rendered as a film. A navy cover titled "the pages still to fill" opens; five spreads rise and fold in turn. The scroll plays the film forwards and backwards. |
| Her two lines and the five captions | Real text | The same real text, unchanged. Captions show one at a time under the book. |
| Everything else | | Identical |

The five spreads, in order, match her five captions: a house and a key on a signpost (the keys); a flower arch
and two figures (the day you said yes); a toddler and a pair of small shoes (first steps); a graduate tossing a
cap under bunting (graduation day); two grey-haired figures on a bench under a tree with a teapot (a slow
Tuesday, much later).

## Wording

No new words. The cover title repeats her existing line "the pages still to fill". Because it is inside the
picture it cannot be read by a screen reader or changed without a new render; the same line is on the page as
text.

## Compliance notes

- Figures are paper cut-outs with blank faces. No real people, no clients.
- Nothing shows money, coins, charts, products or documents.
- The scenes are life events a visitor may be working towards, not outcomes on offer. Same footing as the
  album idea in design 06 (checklist tab 5).
- Made with an AI tool (Dreamina Motion Studio). The footer line about illustrations covers it.

## How it is built

- `previews/art/gen/15-popup-book.mp4`: the clip as it came from Dreamina (30 s, 1920 × 1080, silent).
- `previews/art/prep-pop.py` turns it into 197 still frames: every frame of each page-turn, three of each hold.
  It divides out the clip's cream background so it becomes white, and crops to the book.
- The page draws the frames to a canvas with "multiply" over the paper, so there is no visible edge between film
  and page. The scroll position picks the frame; each spread gets the same share of the scroll.
- Frames load after the cover's own pictures: a coarse pass first (every 8th), then the rest.
- Phone gets 720 px frames, laptop 1200 px.
- Still page (reduced motion or no JavaScript): the five spreads as five small pictures with their captions.
- Rebuild: `python3 previews/art/build-08.py`. The file is generated; change the script, not the page.

## Tested, and not

Headless Chromium, 2 Dec 2026: no script errors and no sideways scroll at 1280 × 800 and 390 × 844; all 197
frames load; the still page shows five pictures and captions with reduced motion and with JavaScript off.
Weight, whole page scrolled: 2.46 MB on a phone (design 06: 1.69 MB), 3.64 MB on a laptop (06: 1.85 MB). At
load the phone has fetched 1.24 MB, of which 0.87 MB is book frames that arrive after the cover.

Not tested: a real phone, iPhone Safari, in-app browsers, a slow connection, frame rate while scrolling.
Design 06's other checks were not re-run on this file.

## Known

- The book is flat paper cut-out art. The rest of the site is watercolour painting. They share a palette but
  not a hand; side by side with section 3 the difference shows.
- The pop-up pieces are small on wide, mostly empty pages.
- The wedding figures face the viewer (blank faces). The prompt asked for "seen from behind".
- One render was made. It cost 104 Dreamina credits; the tool's estimate before starting was about 61.
