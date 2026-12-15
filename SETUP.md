# How this profile works

The README is a stack of SVG slices that line up into one console window. The design and
generator come from [georgekobaidze/georgekobaidze](https://github.com/georgekobaidze/georgekobaidze)
(MIT, Copyright (c) 2026 Giorgi Kobaidze; the license is in `tools/profile/LICENSE`).
The JetBrains Mono fonts are under the SIL Open Font License (`tools/profile/fonts/OFL.txt`).

## Pieces

- `tools/profile/fetch.py` reads GitHub (stats, contribution calendar, pinned repos, newest
  release per repo) into `tools/profile/data/*.json`.
- `tools/profile/render.py` draws the SVGs into `assets/`.
- `tools/profile/readme.py` writes `README.md`.
- `.github/workflows/update-profile.yml` runs all three every day at 04:17 UTC, and on any
  push that changes the generator.

## Changing things

- Projects: pin or unpin repositories on your GitHub profile. The cards follow.
- Header text, links and stack: edit the constants at the top of each section in `render.py`.
- Colors: `CYAN`, `MAGENTA` and `GREEN` near the top of `render.py`.

## Run it locally

```bash
python3 -m venv .venv && .venv/bin/pip install fonttools==4.62.1 brotli==1.2.0
GITHUB_TOKEN=$(gh auth token) .venv/bin/python tools/profile/fetch.py
.venv/bin/python tools/profile/render.py && .venv/bin/python tools/profile/readme.py
python3 tools/preview.py   # writes preview-dark.html, rendered by GitHub's own Markdown API
```

## Going back to an older design

Each earlier version is saved on its own branch. To restore the one from before this design:

```bash
git rm -rq . && git checkout backup/readme-2026-12-15 -- . && git commit -m "Restore previous profile README" && git push
```
