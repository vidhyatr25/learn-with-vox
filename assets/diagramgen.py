#!/usr/bin/env python3
"""
Learn with Vox — diagram generator.

Define an architecture ONCE as a spec, get:
  - <name>.excalidraw   (editable at excalidraw.com)
  - <name>.svg          (vector)
  - <name>.pdf          (print / slides)
  - <name>.jpg          (share / CV)
  - <name>.htmlfrag     (animated pipeline to paste into an episode)

Spec format (see EP01 at bottom):
  nodes: list of {id, label, sub, color}
  edges: list of (from_id, to_id, optional_label)
Layout is automatic left-to-right; branches supported via 'row'.
"""
import json, uuid, os, math

# palette (mirrors vox.css)
COLORS = {
    "amber":  "#ffb03a",
    "cyan":   "#37d1c4",
    "violet": "#8b7cff",
    "rose":   "#ff6b8a",
    "lime":   "#9ee65a",
    "ink":    "#0c1119",
    "panel":  "#18222f",
    "line":   "#25303f",
    "text":   "#e6edf5",
    "mute":   "#7f8ea3",
}

# ---- geometry ----
NODE_W, NODE_H = 170, 90
GAP_X, GAP_Y   = 90, 60
PAD            = 60

def _rid():
    return uuid.uuid4().hex[:8]

def _layout(nodes):
    """Assign x,y. row defaults to 0; nodes in same row flow left-to-right by order."""
    rows = {}
    for n in nodes:
        rows.setdefault(n.get("row", 0), []).append(n)
    positions = {}
    for row, items in rows.items():
        for i, n in enumerate(items):
            x = PAD + i * (NODE_W + GAP_X)
            y = PAD + row * (NODE_H + GAP_Y)
            positions[n["id"]] = (x, y)
    return positions

# ---------------- Excalidraw ----------------
def _excali_rect(x, y, w, h, stroke, bg, rid):
    return {
        "id": rid, "type": "rectangle", "x": x, "y": y, "width": w, "height": h,
        "angle": 0, "strokeColor": stroke, "backgroundColor": bg, "fillStyle": "solid",
        "strokeWidth": 2, "strokeStyle": "solid", "roughness": 0, "opacity": 100,
        "groupIds": [], "frameId": None, "roundness": {"type": 3},
        "seed": int(uuid.uuid4().int % 2**31), "version": 1, "versionNonce": int(uuid.uuid4().int % 2**31),
        "isDeleted": False, "boundElements": [], "updated": 1, "link": None, "locked": False,
    }

def _excali_text(x, y, w, text, color, size=20, bold=False):
    return {
        "id": _rid(), "type": "text", "x": x, "y": y, "width": w, "height": size + 6,
        "angle": 0, "strokeColor": color, "backgroundColor": "transparent", "fillStyle": "solid",
        "strokeWidth": 1, "strokeStyle": "solid", "roughness": 0, "opacity": 100,
        "groupIds": [], "frameId": None, "roundness": None,
        "seed": int(uuid.uuid4().int % 2**31), "version": 1, "versionNonce": int(uuid.uuid4().int % 2**31),
        "isDeleted": False, "boundElements": [], "updated": 1, "link": None, "locked": False,
        "text": text, "fontSize": size, "fontFamily": 3, "textAlign": "center",
        "verticalAlign": "middle", "containerId": None, "originalText": text,
        "lineHeight": 1.25, "baseline": size,
    }

def _excali_arrow(p1, p2, color):
    return {
        "id": _rid(), "type": "arrow", "x": p1[0], "y": p1[1],
        "width": p2[0]-p1[0], "height": p2[1]-p1[1], "angle": 0,
        "strokeColor": color, "backgroundColor": "transparent", "fillStyle": "solid",
        "strokeWidth": 2, "strokeStyle": "solid", "roughness": 0, "opacity": 100,
        "groupIds": [], "frameId": None, "roundness": {"type": 2},
        "seed": int(uuid.uuid4().int % 2**31), "version": 1, "versionNonce": int(uuid.uuid4().int % 2**31),
        "isDeleted": False, "boundElements": [], "updated": 1, "link": None, "locked": False,
        "points": [[0, 0], [p2[0]-p1[0], p2[1]-p1[1]]], "lastCommittedPoint": None,
        "startBinding": None, "endBinding": None, "startArrowhead": None, "endArrowhead": "arrow",
    }

def build_excalidraw(spec):
    pos = _layout(spec["nodes"])
    elems = []
    for n in spec["nodes"]:
        x, y = pos[n["id"]]
        stroke = COLORS.get(n.get("color", "cyan"), COLORS["cyan"])
        elems.append(_excali_rect(x, y, NODE_W, NODE_H, stroke, COLORS["panel"], _rid()))
        elems.append(_excali_text(x, y + 20, NODE_W, n["label"], COLORS["text"], 20))
        if n.get("sub"):
            elems.append(_excali_text(x, y + 50, NODE_W, n["sub"], COLORS["mute"], 14))
    for e in spec["edges"]:
        a, b = pos[e[0]], pos[e[1]]
        # connect right-center of a to left-center of b (or top/bottom if same column)
        p1 = (a[0] + NODE_W, a[1] + NODE_H/2)
        p2 = (b[0], b[1] + NODE_H/2)
        if abs(a[0]-b[0]) < 5:  # vertical branch
            p1 = (a[0] + NODE_W/2, a[1] + NODE_H)
            p2 = (b[0] + NODE_W/2, b[1])
        elems.append(_excali_arrow(p1, p2, COLORS["amber"]))
    return {
        "type": "excalidraw", "version": 2, "source": "learn-with-vox",
        "elements": elems,
        "appState": {"viewBackgroundColor": COLORS["ink"], "gridSize": None},
        "files": {},
    }

# ---------------- SVG (for pdf/jpg) ----------------
def build_svg(spec):
    pos = _layout(spec["nodes"])
    maxx = max(x for x, y in pos.values()) + NODE_W + PAD
    maxy = max(y for x, y in pos.values()) + NODE_H + PAD
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{maxx}" height="{maxy}" viewBox="0 0 {maxx} {maxy}">']
    out.append(f'<rect width="{maxx}" height="{maxy}" fill="{COLORS["ink"]}"/>')
    out.append('<defs><marker id="ah" markerWidth="10" markerHeight="10" refX="8" refY="3" orient="auto">'
               f'<path d="M0,0 L8,3 L0,6 Z" fill="{COLORS["amber"]}"/></marker></defs>')
    # edges first
    for e in spec["edges"]:
        a, b = pos[e[0]], pos[e[1]]
        if abs(a[0]-b[0]) < 5:
            x1, y1 = a[0]+NODE_W/2, a[1]+NODE_H
            x2, y2 = b[0]+NODE_W/2, b[1]
        else:
            x1, y1 = a[0]+NODE_W, a[1]+NODE_H/2
            x2, y2 = b[0], b[1]+NODE_H/2
        out.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{COLORS["amber"]}" '
                   f'stroke-width="2" marker-end="url(#ah)"/>')
    # nodes
    for n in spec["nodes"]:
        x, y = pos[n["id"]]
        stroke = COLORS.get(n.get("color", "cyan"), COLORS["cyan"])
        out.append(f'<rect x="{x}" y="{y}" width="{NODE_W}" height="{NODE_H}" rx="14" '
                   f'fill="{COLORS["panel"]}" stroke="{stroke}" stroke-width="2"/>')
        out.append(f'<text x="{x+NODE_W/2}" y="{y+38}" fill="{COLORS["text"]}" font-size="20" '
                   f'font-family="monospace" font-weight="600" text-anchor="middle">{n["label"]}</text>')
        if n.get("sub"):
            out.append(f'<text x="{x+NODE_W/2}" y="{y+62}" fill="{COLORS["mute"]}" font-size="13" '
                       f'font-family="monospace" text-anchor="middle">{n["sub"]}</text>')
    out.append('</svg>')
    return "\n".join(out)

# ---------------- animated HTML fragment ----------------
def build_htmlfrag(spec):
    parts = ['<div class="pipe">']
    row_nodes = [n for n in spec["nodes"] if n.get("row", 0) == 0]
    for i, n in enumerate(row_nodes):
        stroke = n.get("color", "cyan")
        parts.append(
            f'<div class="node"><div class="ico">{n.get("ico","▪")}</div>'
            f'<div class="t">{n["label"]}</div><div class="s">{n.get("sub","")}</div></div>'
        )
        if i < len(row_nodes) - 1:
            parts.append('<div class="arrowx flow"><span>→</span></div>')
    parts.append('</div>')
    return "\n".join(parts)

# ---------------- driver ----------------
def generate(spec, outdir, name):
    os.makedirs(outdir, exist_ok=True)
    base = os.path.join(outdir, name)
    # excalidraw
    with open(base + ".excalidraw", "w") as f:
        json.dump(build_excalidraw(spec), f, indent=2)
    # svg
    svg = build_svg(spec)
    with open(base + ".svg", "w") as f:
        f.write(svg)
    # pdf + jpg via cairosvg / PIL
    import cairosvg
    cairosvg.svg2pdf(bytestring=svg.encode(), write_to=base + ".pdf")
    cairosvg.svg2png(bytestring=svg.encode(), write_to=base + ".png", scale=2)
    from PIL import Image
    im = Image.open(base + ".png").convert("RGB")
    im.save(base + ".jpg", "JPEG", quality=92)
    # html fragment
    with open(base + ".htmlfrag", "w") as f:
        f.write(build_htmlfrag(spec))
    return base


# ================= EPISODE 01 SPEC =================
EP01 = {
    "nodes": [
        {"id": "client", "label": "Client",   "sub": "React + TS",   "color": "cyan",   "ico": "💻"},
        {"id": "cdn",    "label": "CDN",       "sub": "CloudFront",   "color": "amber",  "ico": "🌐"},
        {"id": "app",    "label": "App",       "sub": "Lambda / ECS", "color": "violet", "ico": "⚙️"},
        {"id": "cache",  "label": "Cache",     "sub": "Redis",        "color": "rose",   "ico": "⚡"},
        {"id": "db",     "label": "Store",     "sub": "DynamoDB",     "color": "lime",   "ico": "🗄️"},
    ],
    "edges": [
        ("client", "cdn"), ("cdn", "app"), ("app", "cache"), ("cache", "db"),
    ],
}

if __name__ == "__main__":
    out = generate(EP01, "/home/claude/vox/systemdesign/diagrams", "01-url-shortener")
    print("generated:", out + ".{excalidraw,svg,pdf,jpg,png,htmlfrag}")
