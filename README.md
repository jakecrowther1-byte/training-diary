# Training Diary · Jake Arkwright

Live site: https://jakecrowther1-byte.github.io/training-diary/

An ongoing training diary: the current plan by phase (2026/27 track season, then the Launceston Half build, then the next block), upcoming races, weekly diary entries, every race since 2022 adjusted for hills and heat, and fitness trends.

- `index.html` is the page (no build step).
- `data.json` holds the data. The Sunday check-in updates it each week. New races and schedule changes only appear here after Jake approves them.

Race times are total activity time over the official distance. Hill adjustments come from Garmin FIT altitude data; heat is estimated from typical conditions until recorded weather is filled in.

## Editing the pages

`index.html` (Schedule) and `history.html` (History) are generated. Edit `build/src.html`, then run `python3 build/build.py`. The data lives in `data.json`.
