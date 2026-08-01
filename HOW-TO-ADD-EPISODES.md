# Learn with Vox — how to add lessons

## Folder layout
```
vox/
  index.html                     ← hub (lists lessons)
  assets/
    vox.css                      ← base design tokens + teaching blocks
    lesson.css                   ← lesson-app layout (sidebar, steps, 3-option blocks)
    lesson.js                    ← step navigation + saved progress (localStorage)
    diagramgen.py                ← diagram → excalidraw/svg/pdf/jpg
  systemdesign/
    01-url-shortener.html        ← the lesson template
    diagrams/                    ← generated diagram exports
```

## Lesson format (the teaching method)
Every lesson is a sequence of `<section class="screen">` steps inside `<main class="stage">`, with a matching `<button class="snav">` in the sidebar `<ol>`. The arc:

0. Understand the problem   (analogy → technical → why)
1. Functional requirements  (IN/OUT scope chips)
2. Non-functional reqs      (the -ilities)
3. Capacity estimation      (.calc block)
4. API design               (.api table)
5. High-level design        (.pipe diagram FIRST — the whole shape)
6-8. Deep dives             (one hard part each)
9. Recap                    (the reusable method)

### Deep-dive pattern (the core unit)
For each hard sub-problem, use `.options3` with THREE `.opt` cards
(mark the best one `.opt winner` + add a `<div class="crown">★ BEST</div>`),
then a `.verdict` explaining the pick, then `.maps` with three `.map` cards:
`.map.generic` (the general principle), `.map.aws` (AWS services),
`.map.pop` (most-used real-world tech).

## Add a new lesson
1. Copy `systemdesign/01-url-shortener.html` → `02-xxx.html`.
2. Update `<title>`, the sidebar `.lesson-meta`, and each step's content.
3. Keep sidebar `<button class="snav">` count == number of `.screen` sections.
4. Generate its diagram (see below), point the `.export-bar` links at it.
5. Bottom script: `Vox.initLesson('02');` (unique id — drives saved progress).
6. Register a card on `index.html` (copy the `<a class="ep">` block).

## Navigation & progress (already built in)
- Sidebar click = jump anywhere. Next/Prev = guided path. ← → arrows work too.
- "Got it" / "Revise" buttons mark each step; a meter shows % done.
- Progress saved per-lesson in localStorage — students resume where they left.
  (Only works when served over http/https, e.g. GitHub Pages — not file://.)

## Diagrams: define once → all formats
`python3 assets/diagramgen.py` — see the EP01 spec inside. Emits
`.excalidraw` (edit at excalidraw.com), `.svg`, `.pdf`, `.jpg`, `.png`,
and an `.htmlfrag` pipeline. Needs `cairosvg` + `Pillow`.

## Design tokens
All colors are CSS variables at the top of `vox.css`.

## System maps (the Databricks-style hero diagram)
`assets/mapgen.py` builds the one-glance annotated map per lesson. Edit the
`build_svg()` layout (groups, chips, curves) for your topic, then run
`python3 assets/mapgen.py`. It emits `.svg` (sharp + editable), `.pdf`, `.png`,
`.jpg` into `diagrams/`. The lesson page (`01-url-shortener.html`) is now just:
map image + legend + export buttons + a short "how to read this map" note.
Helpers: `group(x,y,w,h,title,accent)`, `chip(x,y,w,label,sub,accent,icon)`,
`curve(x1,y1,x2,y2,accent,label)`. Colors are in the `C` dict.
