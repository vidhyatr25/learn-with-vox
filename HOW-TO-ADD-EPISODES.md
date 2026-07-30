# Learn with Vox — how to add episodes

## Folder layout
```
vox/
  index.html                     ← the hub (lists categories + episodes)
  assets/
    vox.css                      ← shared design system (all colors, layout blocks)
    vox.js                       ← progress bar, scroll-reveal, auto-play toggle
  systemdesign/
    01-url-shortener.html        ← Episode 01 (use as your template)
  coding/                        ← empty, reserved for later
  HOW-TO-ADD-EPISODES.md         ← this file
```

## To add a new System Design episode (e.g. Rate Limiter)

1. **Copy** `systemdesign/01-url-shortener.html` → `systemdesign/02-rate-limiter.html`.
2. Edit the `<title>`, the bar `<span>` (Ep. 02), and the hero `<h1>`.
3. Replace the six `<section class="step">` blocks with your content. Reuse the ready-made pieces from `vox.css`:
   - `.stats` + `.stat` — the number/label cards
   - `.pipe` + `.node` + `.arrowx flow` — the animated architecture pipeline
   - `.paths` + `.path` — two-column read/write style comparison
   - `.cards` + `.card.p` / `.card.q` — pro/con or trade-off cards
   - `.demo` — an interactive box (wire up your own JS at the bottom)
   - `.bite` — the "say it in one breath" soundbite box
4. Keep the last two script lines:
   ```html
   <script src="../assets/vox.js"></script>
   <script> /* your demo JS */ Vox.initEpisode(); </script>
   ```
   `Vox.initEpisode()` turns on the progress bar, scroll reveals, and the auto-play toggle automatically.
5. **Register it on the hub**: open `index.html`, copy the `<a class="ep">` card inside the System Design grid, point `href` at your new file, and update the number/title/pills. Bump the `#sd-count` text.

## Scenes = auto-play stops
Auto-play walks through `<header>`, every `<section class="step">`, and `<footer>` in order. So each `.step` you add automatically becomes a scene — no extra wiring.

## Adding the Coding category later
The `coding/` folder and a locked category block already exist in `index.html`. When ready: build `coding/01-xxx.html` from the same template, remove the `.locked` class from that category, and add real episode cards.

## Diagrams: define once → animated + Excalidraw + PDF + JPG

`assets/diagramgen.py` turns a small spec into every diagram format at once.

1. Open `diagramgen.py`, copy the `EP01` spec, rename it (e.g. `EP02`):
   ```python
   EP02 = {
     "nodes": [
       {"id":"client","label":"Client","sub":"React","color":"cyan","ico":"💻"},
       {"id":"gw","label":"Gateway","sub":"API GW","color":"amber","ico":"🚪"},
       # ... color ∈ amber|cyan|violet|rose|lime
     ],
     "edges": [("client","gw"), ("gw","...")],
   }
   ```
2. At the bottom, point `generate()` at it:
   ```python
   generate(EP02, "vox/systemdesign/diagrams", "02-rate-limiter")
   ```
3. Run `python3 vox/assets/diagramgen.py`. You get, in `diagrams/`:
   - `.excalidraw` — open/edit at excalidraw.com
   - `.svg` `.pdf` `.jpg` `.png` — share / slides / CV
   - `.htmlfrag` — the animated `<div class="pipe">…</div>` to paste into your episode
4. In the episode HTML, paste the `.htmlfrag` where the pipeline goes, and add the export bar pointing at your new files:
   ```html
   <div class="export-bar"><span class="export-lbl">Export this diagram →</span>
     <a class="export-btn" href="diagrams/02-rate-limiter.excalidraw" download>✎ .excalidraw</a>
     <a class="export-btn" href="diagrams/02-rate-limiter.svg" download>◆ SVG</a>
     <a class="export-btn" href="diagrams/02-rate-limiter.pdf" download>▤ PDF</a>
     <a class="export-btn" href="diagrams/02-rate-limiter.jpg" download>▦ JPG</a>
   </div>
   ```

Requires `cairosvg` and `Pillow` (`pip install cairosvg pillow --break-system-packages`).

## Design tokens
All colors live as CSS variables at the top of `vox.css` (`--amber`, `--cyan`, `--violet`, `--rose`, `--lime`). Change them once there and the whole site re-themes.
