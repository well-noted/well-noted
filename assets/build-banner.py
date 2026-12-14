"""Regenerates banner-light.svg and banner-dark.svg next to this script.
Edit the text or palette below, then run: python3 build-banner.py"""
import os, sys

PAL = {
  "light": dict(bg="#f4efe4", paper="#fbf8f1", ink="#1b2330", muted="#566070", line="#ddd3c0",
                accent="#a2401d", teal="#1d6560", core_fill="#17212e", core_ink="#f0a07a"),
  "dark":  dict(bg="#10161e", paper="#17212e", ink="#ece6d8", muted="#aab4c2", line="#2f3c4f",
                accent="#ee8a5e", teal="#6cc0b6", core_fill="#ee8a5e", core_ink="#10161e"),
}
W, H = 1280, 400
SERIF = "'Iowan Old Style','Palatino Linotype',Palatino,'Book Antiqua',Georgia,serif"
MONO = "ui-monospace,'SF Mono','Cascadia Mono',Menlo,Consolas,monospace"
SANS = "ui-sans-serif,system-ui,-apple-system,'Segoe UI',Roboto,Helvetica,Arial,sans-serif"

# graph (centre + five section nodes + three project satellites), mirrors the portfolio's map
cx, cy = 1010, 200
nodes = [  # num, label, x, y
  ("01", "Systems",       880, 106),
  ("02", "ABM",           1010, 70),
  ("03", "Institutional", 1136, 108),
  ("04", "Media",         1172, 244),
  ("05", "Governance",    1040, 330),
  ("06", "About",          868, 262),
]
subs = [("WikiSage", 826, 44), ("Logos", 936, 30), ("PuppetStudio", 1196, 40)]
sub_parent = [0, 0, 2]

def build(mode):
    p = PAL[mode]
    o = []
    o.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" '
             f'aria-labelledby="t d"><title id="t">Thomas E. Tuoti</title>'
             f'<desc id="d">AI Systems Strategist and Complex Systems Researcher. A map of five work areas around a central node.</desc>')
    o.append(f'<rect width="{W}" height="{H}" rx="18" fill="{p["bg"]}"/>')
    o.append(f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="17" fill="none" stroke="{p["line"]}" stroke-width="2"/>')
    # accent rule
    o.append(f'<rect x="64" y="72" width="44" height="4" rx="2" fill="{p["accent"]}"/>')
    o.append(f'<text x="64" y="106" font-family="{MONO}" font-size="15" font-weight="600" letter-spacing="2.6" fill="{p["accent"]}">PORTFOLIO &amp; SYSTEMS ARCHITECTURE</text>')
    o.append(f'<text x="62" y="192" font-family="{SERIF}" font-size="78" font-weight="600" letter-spacing="-2.4" fill="{p["ink"]}">Thomas E. Tuoti</text>')
    o.append(f'<text x="64" y="240" font-family="{SERIF}" font-size="27" fill="{p["ink"]}">AI Systems Strategist <tspan fill="{p["teal"]}" font-style="italic">&amp;</tspan> Complex Systems Researcher</text>')
    o.append(f'<text font-family="{SANS}" font-size="19" fill="{p["muted"]}"><tspan x="64" y="290">Bridging content strategy, generative AI architecture,</tspan><tspan x="64" y="318">and institutional storytelling.</tspan></text>')
    # edges
    o.append(f'<g stroke="{p["line"]}" stroke-width="2" fill="none">')
    # faint ring
    ring = [0,1,2,3,4,5,0]
    pts = " ".join(f"{nodes[i][2]},{nodes[i][3]}" for i in ring)
    o.append(f'<polyline points="{pts}" stroke-dasharray="3 6"/>')
    o.append('</g>')
    o.append(f'<g stroke="{p["muted"]}" stroke-opacity=".55" stroke-width="2">')
    for n in nodes:
        o.append(f'<line x1="{cx}" y1="{cy}" x2="{n[2]}" y2="{n[3]}"/>')
    for (name, x, y), par in zip(subs, sub_parent):
        o.append(f'<line x1="{nodes[par][2]}" y1="{nodes[par][3]}" x2="{x}" y2="{y}"/>')
    o.append('</g>')
    # satellites
    for name, x, y in subs:
        anchor = "end" if x < 900 else ("middle" if x > 1150 else "start")
        tx = x - 16 if anchor == "end" else (x + 16 if anchor == "start" else x)
        ty = y + 5 if anchor != "middle" else y + 28
        o.append(f'<circle cx="{x}" cy="{y}" r="8" fill="{p["teal"]}"/>')
        o.append(f'<text x="{tx}" y="{ty}" text-anchor="{anchor}" font-family="{MONO}" font-size="13" fill="{p["muted"]}">{name}</text>')
    # section nodes
    for i, (num, label, x, y) in enumerate(nodes):
        o.append(f'<circle cx="{x}" cy="{y}" r="27" fill="{p["paper"]}" stroke="{p["accent"]}" stroke-width="2.5"/>')
        o.append(f'<text x="{x}" y="{y+5}" text-anchor="middle" font-family="{MONO}" font-size="14" font-weight="700" fill="{p["accent"]}">{num}</text>')
        ly = y + 50 if y < 300 else y + 52
        o.append(f'<text x="{x}" y="{ly}" text-anchor="middle" font-family="{SERIF}" font-size="16" font-weight="600" fill="{p["ink"]}">{label}</text>')
    # core
    o.append(f'<circle cx="{cx}" cy="{cy}" r="36" fill="{p["core_fill"]}"/>')
    o.append(f'<text x="{cx}" y="{cy+9}" text-anchor="middle" font-family="{SERIF}" font-size="26" font-weight="700" fill="{p["core_ink"]}">TT</text>')
    o.append('</svg>')
    return "\n".join(o)

outdir = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.abspath(__file__))
for m in ("light", "dark"):
    open(f"{outdir}/banner-{m}.svg", "w").write(build(m))
