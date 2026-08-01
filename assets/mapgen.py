#!/usr/bin/env python3
"""
Learn with Vox — SYSTEM MAP generator (Databricks-style hero diagram).
One annotated map per lesson: central plane + labeled component groups.
Emits .svg (sharp, editable) ; PDF/PNG/JPG via cairosvg.
Text labels + simple inline icons only (no trademarked logos).
"""
import cairosvg, os

C = dict(ink="#0c1119", panel="#141d2b", panel2="#1a2534", line="#26313f",
         mute="#8494a8", text="#e8eef6", amber="#ffb03a", cyan="#37d1c4",
         violet="#8b7cff", rose="#ff6b8a", lime="#9ee65a", teal="#2dd4bf")

W, H = 1280, 860

def esc(s): return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;")

def chip(x, y, w, label, sub="", accent="cyan", icon="▪"):
    a = C[accent]
    o = [f'<g>']
    o.append(f'<rect x="{x}" y="{y}" width="{w}" height="46" rx="10" fill="{C["panel2"]}" stroke="{C["line"]}"/>')
    o.append(f'<circle cx="{x+22}" cy="{y+23}" r="11" fill="none" stroke="{a}" stroke-width="1.5"/>')
    o.append(f'<text x="{x+22}" y="{y+27}" fill="{a}" font-size="12" font-family="monospace" text-anchor="middle">{icon}</text>')
    ty = y + (23 if not sub else 19)
    o.append(f'<text x="{x+42}" y="{ty}" fill="{C["text"]}" font-size="13" font-family="monospace" font-weight="600">{esc(label)}</text>')
    if sub:
        o.append(f'<text x="{x+42}" y="{y+34}" fill="{C["mute"]}" font-size="10.5" font-family="monospace">{esc(sub)}</text>')
    o.append('</g>')
    return "\n".join(o)

def group(x, y, w, h, title, accent):
    a = C[accent]
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="16" fill="rgba(255,255,255,0.015)" stroke="{C["line"]}"/>'
            f'<rect x="{x+16}" y="{y-11}" width="{14+len(title)*7.4}" height="22" rx="11" fill="{a}"/>'
            f'<text x="{x+23}" y="{y+4}" fill="{C["ink"]}" font-size="11" font-family="monospace" font-weight="700" letter-spacing="1">{esc(title)}</text>')

def curve(x1,y1,x2,y2,accent,label=""):
    a=C[accent]; mx=(x1+x2)/2
    p=f'<path d="M{x1},{y1} C{mx},{y1} {mx},{y2} {x2},{y2}" fill="none" stroke="{a}" stroke-width="2" opacity="0.75"/>'
    dot=f'<circle cx="{x1}" cy="{y1}" r="3.5" fill="{a}"/>'
    lab=""
    if label:
        lab=f'<text x="{x1+14}" y="{y1-7}" fill="{a}" font-size="10.5" font-family="monospace">{esc(label)}</text>'
    return p+dot+lab

def build_svg():
    o=[f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}" font-family="monospace">']
    o.append(f'<rect width="{W}" height="{H}" fill="{C["ink"]}"/>')
    # subtle radial glows
    o.append(f'<defs><radialGradient id="g1" cx="50%" cy="30%" r="60%"><stop offset="0%" stop-color="{C["violet"]}" stop-opacity="0.08"/><stop offset="100%" stop-color="{C["ink"]}" stop-opacity="0"/></radialGradient></defs>')
    o.append(f'<rect width="{W}" height="{H}" fill="url(#g1)"/>')
    # title
    o.append(f'<text x="{W/2}" y="52" fill="{C["text"]}" font-size="26" font-weight="700" text-anchor="middle" font-family="Space Grotesk, sans-serif">URL Shortener — System Map</text>')
    o.append(f'<text x="{W/2}" y="76" fill="{C["mute"]}" font-size="13" text-anchor="middle">one short code · billions of redirects · read-heavy 100:1</text>')

    # ---- left: who calls ----
    o.append(group(40,140,210,150,"WHO CALLS",'cyan'))
    o.append(chip(60,165,170,"Browser / User","clicks a short link",'cyan','◐'))
    o.append(chip(60,220,170,"API client","POST /shorten",'cyan','⌘'))

    # ---- CENTER: control plane ----
    cx,cy,cw,ch=470,150,330,150
    o.append(f'<rect x="{cx}" y="{cy}" width="{cw}" height="{ch}" rx="18" fill="{C["panel"]}" stroke="{C["amber"]}" stroke-width="2"/>')
    o.append(f'<rect x="{cx+18}" y="{cy-13}" width="150" height="26" rx="13" fill="{C["amber"]}"/>')
    o.append(f'<text x="{cx+34}" y="{cy+4}" fill="{C["ink"]}" font-size="12" font-weight="700" letter-spacing="1">CONTROL PLANE</text>')
    o.append(f'<text x="{cx+cw/2}" y="{cy+52}" fill="{C["text"]}" font-size="17" font-weight="700" text-anchor="middle">CDN + API Gateway</text>')
    o.append(f'<text x="{cx+cw/2}" y="{cy+76}" fill="{C["mute"]}" font-size="12" text-anchor="middle">edge cache · routing · rate limit</text>')
    o.append(f'<text x="{cx+cw/2}" y="{cy+104}" fill="{C["cyan"]}" font-size="12" text-anchor="middle" font-family="monospace">301/302 redirect · &lt;100ms</text>')
    o.append(f'<text x="{cx+cw/2}" y="{cy+126}" fill="{C["mute"]}" font-size="11" text-anchor="middle">stateless app tier scales out →</text>')

    # connect left -> center (from right edge of chips to left edge of plane)
    o.append(curve(230,188,470,200,'cyan',''))
    o.append(curve(230,243,470,240,'cyan','authenticate'))

    # ---- right groups (branches) ----
    gx=880; gw=360
    # Read path
    o.append(group(gx,120,gw,96,"READ PATH · 99%",'teal'))
    o.append(chip(gx+18,142,gw-36,"Edge cache → Redis → Store","hot codes served from RAM",'teal','⚡'))
    o.append(chip(gx+18,190,gw-36,"Cache-aside","no invalidation (codes immutable)",'teal','◇'))
    # Write path
    o.append(group(gx,250,gw,96,"WRITE PATH · 1%",'rose'))
    o.append(chip(gx+18,272,gw-36,"Validate → allocate id → save","POST /shorten",'rose','✎'))
    o.append(chip(gx+18,320,gw-36,"base62 · block allocation","collision-free, no bottleneck",'rose','#'))
    # Storage
    o.append(group(gx,380,gw,96,"STORAGE",'violet'))
    o.append(chip(gx+18,402,gw-36,"Key-value store","shortCode → longUrl",'violet','🗄'))
    o.append(chip(gx+18,450,gw-36,"TTL auto-expiry · sharded","AP: available > consistent",'violet','⧗'))
    # Analytics
    o.append(group(gx,510,gw,96,"ANALYTICS · async",'lime'))
    o.append(chip(gx+18,532,gw-36,"Click event → stream","never blocks redirect",'lime','📊'))
    o.append(chip(gx+18,580,gw-36,"Aggregate → stats store","GET /stats/{code}",'lime','∑'))

    # center -> right branches
    o.append(curve(800,190,880,168,'teal','read'))
    o.append(curve(800,215,880,298,'rose','write'))
    o.append(curve(800,250,880,428,'violet','persist'))
    o.append(curve(800,275,880,558,'lime','log'))

    # ---- bottom: ID generation focus ----
    by=640
    o.append(group(40,by,760,150,"UNIQUE ID GENERATION — the hard part",'amber'))
    o.append(chip(60,by+24,230,"counter → base62","1,000,001 → 4C93",'amber','▸'))
    o.append(chip(60,by+78,230,"block allocation","each server leases 1000 ids",'amber','▤'))
    o.append(f'<text x="310" y="{by+40}" fill="{C["text"]}" font-size="12.5">Why this wins over hashing or random:</text>')
    o.append(f'<text x="310" y="{by+62}" fill="{C["mute"]}" font-size="12">• collision-free by construction</text>')
    o.append(f'<text x="310" y="{by+82}" fill="{C["mute"]}" font-size="12">• servers rarely touch the counter → no write bottleneck</text>')
    o.append(f'<text x="310" y="{by+102}" fill="{C["mute"]}" font-size="12">• generic: distributed counter · AWS: DynamoDB/Redis INCR · popular: Snowflake</text>')
    o.append(f'<text x="310" y="{by+128}" fill="{C["cyan"]}" font-size="12">7-char base62 = 62⁷ ≈ 3.5 trillion codes</text>')

    # legend
    o.append(f'<text x="{W-40}" y="{H-18}" fill="{C["mute"]}" font-size="11" text-anchor="end">Learn with Vox · read the flow: user → control plane → branches</text>')
    o.append('</svg>')
    return "\n".join(o)

def generate(outdir, name):
    os.makedirs(outdir, exist_ok=True)
    base=os.path.join(outdir,name)
    svg=build_svg()
    open(base+".svg","w").write(svg)
    cairosvg.svg2pdf(bytestring=svg.encode(), write_to=base+".pdf")
    cairosvg.svg2png(bytestring=svg.encode(), write_to=base+".png", scale=2)
    from PIL import Image
    Image.open(base+".png").convert("RGB").save(base+".jpg","JPEG",quality=92)
    return base

if __name__=="__main__":
    b=generate("/home/claude/vox/systemdesign/diagrams","01-url-shortener-map")
    print("map generated:",b+".{svg,pdf,png,jpg}")
