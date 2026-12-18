# Egg colour scorer

A fast, keyboard-driven browser tool for scoring the colour (developmental stage) of insect eggs from microscope photos. It was built for *Euphydryas editha* eggs that failed to hatch after heat-shock experiments, where egg colour is a proxy for how far the embryo developed before dying.

It is a single HTML file. No server, no installation and no internet connection are needed once the previews are made.

## Colour categories

| Key | Category |
|---|---|
| 1 | Green |
| 2 | Yellow |
| 3 | Orange |
| 4 | Brown |
| 5 | Black / partially emerged |
| 6 | Unclear / empty |

## Features

- **One key per egg.** Press 1–6 to score; the next photo opens automatically.
- **Reference eggs.** Each category shows the 4 most typical eggs scored so far, so you can check consistency as you go. They are chosen automatically: the eggs whose measured colour (CIE L\*a\*b\*) is closest to the category median.
- **Same-tube panel.** If photo names mark which tube each egg came from (see Setup), the other eggs from that tube are shown with their scores.
- **Review screen (R).** All scored eggs sorted into colour columns. Drag an egg to another column to change its score.
- **Several scorers.** Each person enters their name. A new scorer can either *continue* the shared set or score everything *independently* from photo 1 with other people's scores hidden (for checking agreement between scorers).
- **CSV export/import (E).** One row per score: `file, egg_id, tube, egg, colour, scorer, scoring_set, note, scored_at`.

## Requirements

- Python 3 with Pillow and NumPy (`pip install pillow numpy`). These are only needed to make the previews.
- Any modern browser (Chrome, Firefox, Safari, Edge).

## Setup

1. Put your photos in one folder. Any file names work, and `.tif`, `.tiff`, `.jpg`, `.jpeg` and `.png` are all read.
   *Optional:* to see eggs from the same tube side by side, end their names with a number and then one letter, e.g. `101-1-2a.tif`, `101-1-2b.tif` or `tube7_a.jpg`, `tube7_b.jpg`. Photos with other names are scored on their own.
2. Copy this repository into that folder as a subfolder, e.g. `_scorer/`.
3. Make the previews and colour measurements:

   ```
   cd /path/to/photo_folder
   python3 _scorer/make_previews.py
   python3 _scorer/egg_colour_features.py
   ```

   This writes `_scorer/previews/` (one small JPEG per photo) and `_scorer/manifest.js`. The original photos are not changed. Re-run both commands whenever photos are added.
4. Open `_scorer/egg_colour_scorer.html` in a browser.

## Keys

| Key | Action |
|---|---|
| 1–6 | Assign colour and go to next |
| → / ← | Next / previous photo |
| Space | Jump to next unscored |
| Z or hold mouse | Zoom (follows cursor) |
| Backspace | Clear score |
| N | Add a note |
| S | Change scorer |
| R | Review by colour (drag to re-score) |
| E | Export CSV |

## Where scores are saved

Scores autosave in the browser on the computer used for scoring, not in the folder. Export a CSV regularly as a backup. To combine scores from several computers, import each CSV with **Import CSV**. If you are scoring independently, do not import other people's CSVs until everyone has finished.

## How reference eggs are chosen

`egg_colour_features.py` measures each egg's mean colour in CIE L\*a\*b\*. It uses pixels in the centre of the image that are saturated or dark (HSV saturation > 0.30 or value < 0.35), which separates the egg from a pale background. The scorer uses these measurements only to pick reference eggs, never to assign scores. The thresholds assume eggs photographed against a pale background; adjust them in the script for other set-ups.

## Citation

If you use this tool, please cite: [paper reference to be added].

## Licence

MIT – see `LICENSE`.
