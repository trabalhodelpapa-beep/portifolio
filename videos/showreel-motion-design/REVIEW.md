# REVIEW.md — Motion Design Résumé Showreel

## Creative calls & discarded storylines
- **Selected:** *One Frame, Four Mediums* (`STORYLINES.md` Storyline A) — proves range across Swiss letterpress kinetic type (`hook`), live SVG cubic-bezier rigging (`craft`), procedural Three.js PBR studio sculpture (`depth`), and 120 BPM beat-cut poster slabs (`rhythm`) before landing on a clean résumé card (`signature`).
- **Not built:** Storyline B (*The Keyframe Machine* single continuous drafting-table pan) and Storyline C (*Type as Architecture* monochrome brutalism).

## What was measured vs. looked at vs. unchecked
- **Measured (`npx hyperframes check --json`):** 0 lint errors, 0 runtime errors, 0 layout errors across 9 samples, 15/15 contrast checks passing (WCAG AA), 0 craft warnings across 120 samples (`step=0.125s`).
- **Looked at (`npx hyperframes snapshot --review` + `--at`):** Inspected `review-beats.jpg`, `review-phone.jpg` (360px phone legibility), `review-seam-01..04.jpg`, and Frame 0 (`0s`). Fixed 5 defects spotted in review: eliminated stray pre-tween iris circle (`craft.html`), moved bezier coordinate readout clear of control handles (`craft.html`), tuned ACESFilmic orange blade color & caption contrast (`depth.html`), delayed shutter centerline reveal until shutters closed (`rhythm.html`), and offset signature cursor onto badge corner so `"SHOWREEL 2026"` text stays clear (`signature.html`).
- **Unchecked / Not heard:** Sound. Per `sound.md` §3, no HeyGen sign-in or local MusicGen model is configured, so the video is delivered silent (`audio_none` info) on an exact 120 BPM (15 frames/beat) grid.

## Weakest shot & future improvement
- **Weakest shot:** `rhythm` Beat 4 (`60 FPS` on cobalt `#2D6BFF`) is the simplest compositionally; with a 120 BPM electronic drum track attached, the 4-beat cuts gain tactile percussive punch.

## Kept warnings
- `timeline_track_too_dense` (lint warning at 4 timed `.clip` elements in `craft.html` and `rhythm.html`): kept intentionally so each scene remains self-contained in one sub-composition file.
- `audio_none` (audio info): kept intentionally because no music source is signed in or installed locally (`sound.md` §3).
