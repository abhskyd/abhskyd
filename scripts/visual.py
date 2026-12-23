"""Small SVG vocabulary shared by the profile and the static site."""

from html import escape
from math import pi, sin, cos
from random import Random

C, V, W, M, G = "#00F5FF", "#A184FF", "#F1F5F9", "#A6B4CC", "#00FFB2"
T = 2 * pi
DEFS = """
<linearGradient id="ice" x2="1" y2=".32"><stop stop-color="#00F5FF"/><stop offset=".46" stop-color="#CAFAFF"/><stop offset=".73" stop-color="#8ea2ff"/><stop offset="1" stop-color="#8B5CF6"/></linearGradient>
<linearGradient id="glass" x2=".3" y2="1"><stop stop-color="#132033"/><stop offset="1" stop-color="#0A0A12"/></linearGradient>
<radialGradient id="mist"><stop stop-color="#133c7d" stop-opacity=".53"/><stop offset="1" stop-color="#050508" stop-opacity="0"/></radialGradient>
<radialGradient id="flare"><stop stop-color="white"/><stop offset=".1" stop-color="#64fcff"/><stop offset="1" stop-color="#2563eb" stop-opacity="0"/></radialGradient>
<pattern id="grid" width="48" height="48" patternUnits="userSpaceOnUse"><path d="M0 48V0H48" stroke="#869cd4" stroke-opacity=".14" fill="none"/></pattern>
<filter id="glow" x="-60%" y="-60%" width="220%" height="220%"><feGaussianBlur stdDeviation="5"/></filter>
"""
STYLE = """<style>
text{font-family:Arial,Helvetica,sans-serif}.mono{font-family:Menlo,Consolas,monospace}
@media(prefers-reduced-motion:no-preference){
.spin{animation:spin 55s linear infinite}.rev{animation:spin 36s linear infinite reverse}
.blink{animation:blink 3s ease-in-out infinite}.cursor{animation:blink 1s steps(2) infinite}
.flow{animation:flow 8s linear infinite}.scan{animation:scan 9s linear infinite}
.trace{animation:trace 14s linear infinite}.boot{animation:boot 11s ease infinite}
}
@keyframes spin{to{transform:rotate(360deg)}}
@keyframes blink{50%{opacity:.23}}
@keyframes flow{to{stroke-dashoffset:-200}}
@keyframes scan{0%{opacity:0;transform:translateY(-160px)}10%,90%{opacity:.32}100%{opacity:0;transform:translateY(160px)}}
@keyframes trace{to{stroke-dashoffset:-1000}}
@keyframes boot{0%,100%{opacity:.12}12%,95%{opacity:1}}
</style>"""


def svg(w, h, title, body, back=True):
    panel = (
        f'<rect width="{w}" height="{h}" rx="22" fill="#050508"/><ellipse cx="{w * 0.78}" cy="0" rx="{w * 0.6}" ry="{h}" fill="url(#mist)" opacity=".5"/>'
        if back
        else ""
    )
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" role="img"><title>{escape(title)}</title><defs>{DEFS}</defs>{STYLE}{panel}{body}</svg>\n'


def txt(x, y, s, size=20, c=W, mono=True, bold=False, spacing=0, anchor="start"):
    return f'<text x="{x}" y="{y}" fill="{c}" font-size="{size}" class="{"mono" if mono else "sans"}" font-weight="{700 if bold else 400}" letter-spacing="{spacing}" text-anchor="{anchor}">{escape(str(s))}</text>'


def path(d, c, width=1, extra=""):
    return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{width}" {extra}/>'


def box(x, y, w, h, r=12, fill="url(#glass)", stroke="#23324b"):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}"/>'


def dot(x, y, r, c, extra=""):
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{c}" {extra}/>'


def group(x, y, body, extra=""):
    return f'<g transform="translate({x} {y}) {extra}">{body}</g>'


def stars(n, w, h, seed=42):
    rng = Random(seed)
    layers = ["", "", ""]
    for _ in range(n):
        x, y = rng.randrange(w), rng.randrange(h)
        i = rng.choices([0, 1, 2], [6, 3, 1])[0]
        layers[i] += f"M{x} {y}h.1"
    return "".join(
        path(
            d,
            [M, "#b5eaff", W][i],
            i * 0.6 + 1,
            f'stroke-linecap="round" opacity="{0.38 + i * 0.19}"',
        )
        for i, d in enumerate(layers)
    )


# A geometric AY monogram with a single warm accent.
MARK = """<path fill="#F5F3ED" fill-rule="evenodd" d="M4 73 23 23H36L55 73H42L38 62H21L17 73ZM25 51H34L29.5 37Z"/>
<path fill="#F5F3ED" d="M46 23H60L72 44 84 23H98L78 57V73H65V57Z"/>
<rect x="85" y="64" width="9" height="9" fill="#E8BA8C"/>"""


def avatar():
    return svg(
        800,
        800,
        "AY monogram",
        '<rect width="800" height="800" fill="#252923"/>'
        + '<rect x="65" y="65" width="670" height="670" fill="none" stroke="#78816b" stroke-width="4"/>'
        + group(108, 111, MARK, "scale(5.8)"),
        False,
    )


def core():
    # Lensed accretion bands, built from broken ellipses at distinct inclinations.
    rng = Random(14)
    out = dot(0, 0, 401, "url(#mist)")
    for r, c, wide in [(146, V, 40), (128, C, 22), (112, W, 8)]:
        out += dot(
            0,
            0,
            r,
            "none",
            f'stroke="{c}" stroke-width="{wide}" opacity=".4" filter="url(#glow)"',
        )
    out += dot(0, 0, 112, "#03040b")
    for i in range(65):
        r = 113 + i**1.33 * 0.55
        out += dot(
            0,
            0,
            round(r, 1),
            "none",
            f'stroke="url(#ice)" stroke-width="{rng.choice([0.6, 1, 1.6])}" stroke-dasharray="{rng.randrange(10, 201)} {rng.randrange(2, 70)}" stroke-dashoffset="{rng.randrange(400)}" opacity="{max(0.08, 1 - i / 32):.2f}"',
        )
    out += dot(0, 0, 111, "none", 'stroke="url(#ice)" stroke-width="2"')
    dust = ""
    for i in range(520):
        a = rng.random() * T
        r = rng.uniform(116, 290)
        dust += f"M{r * cos(a):.1f} {r * sin(a):.1f}l{-0.04 * r * sin(a):.1f} {0.04 * r * cos(a):.1f}"
    thin = 'opacity=".48"'
    out += f'<g class="spin">{path(dust, "url(#ice)", 0.7, thin)}</g>'
    disk = ""
    for i in range(84):
        rx, ry = 145 + i * 3, 19 + i * 0.45
        # Near side crosses the shadow. The far side disappears behind it.
        d = f"M-109 {-ry * 0.66:.1f} C{-rx * 0.81:.1f} {-ry:.1f} {-rx} {-ry * 0.56:.1f} {-rx} 0 A{rx} {ry:.1f} 0 0 0 {rx} 0 C{rx} {-ry * 0.56:.1f} {rx * 0.81:.1f} {-ry:.1f} 109 {-ry * 0.66:.1f}"
        disk += path(
            d,
            "url(#ice)",
            rng.choice([0.6, 0.9, 1.5]),
            f'opacity="{0.91 * (1 - i / 88) ** 2:.2f}" stroke-dasharray="{rng.randrange(40, 190)} {rng.randrange(1, 20)}" stroke-dashoffset="{rng.randrange(120)}"',
        )
    out += (
        '<g transform="rotate(-21)">'
        + path(
            "M-320 0Q0 68 320 0", "url(#ice)", 22, 'filter="url(#glow)" opacity=".48"'
        )
        + disk
    )
    for x, y, r in [(-148, 16, 63), (200, 24, 30), (-265, -20, 10)]:
        out += group(
            x,
            y,
            '<g class="blink">'
            + dot(0, 0, r, "url(#flare)")
            + dot(0, 0, r, "url(#flare)", 'transform="scale(1.7 .055)"')
            + dot(0, 0, 2, W)
            + "</g>",
        )
    out += "</g>"
    ticks = "".join(
        f"M{247 * cos(a * T / 180):.1f} {247 * sin(a * T / 180):.1f}l{(12 if a % 15 == 0 else 4) * cos(a * T / 180):.1f} {(12 if a % 15 == 0 else 4) * sin(a * T / 180):.1f}"
        for a in range(180)
    )
    out += (
        '<g class="rev">'
        + path(ticks, M, 1, 'opacity=".55"')
        + dot(
            0,
            0,
            231,
            "none",
            'stroke="#98bcea" stroke-opacity=".36" stroke-dasharray="128 62 10 92"',
        )
        + dot(0, -231, 4, C)
        + dot(0, 231, 4, V)
        + "</g>"
    )
    return out


def hero():
    body = '<rect width="1200" height="280" rx="8" fill="#252923"/>'
    body += '<path d="M37 24V256M1163 24V256M37 24H1163M37 256H1163" fill="none" stroke="#697461" stroke-width="1"/>'
    body += txt(64, 61, "SOFTWARE DEVELOPER / @abhskyd", 17, "#e8ba8c", True, False, 1.8)
    body += txt(62, 151, "Abhishek Yadav", 78, "#f5f3ed", False, True, -4)
    body += txt(66, 207, "AI   /   Web   /   Systems   /   Blockchain", 22, "#ced3c1", True)
    body += '<g transform="translate(1013 140)">'
    body += '<circle r="88" fill="none" stroke="#78816b" stroke-dasharray="4 6"/><circle r="64" fill="none" stroke="#78816b"/>'
    body += '<path d="M-88 0H88M0 -88V88" stroke="#78816b" stroke-width="1"/>'
    for x, y in [(-61, -61), (61, -61), (-61, 61), (61, 61)]:
        body += f'<rect x="{x-10}" y="{y-10}" width="20" height="20" fill="#252923" stroke="#e8ba8c"/>'
    body += '<circle r="37" fill="#37392f" stroke="#e8ba8c"/>'
    body += txt(0, 9, "AY", 30, "#f5f3ed", False, True, -2, "middle") + '</g>'
    return svg(1200, 280, "Abhishek Yadav · AI, web, systems and blockchain", body, False)


def signature(light):
    ink = "#152337" if light else W
    sub = "#385375" if light else M
    mark = MARK.replace("#F5F3ED", ink).replace("#E8BA8C", "#BF431D" if light else "#E8BA8C")
    body = group(6, 15, mark, "scale(.64)") + txt(
        98, 57, "Abhishek Yadav", 25, ink, False, True
    )
    body += txt(1196, 56, "@abhskyd", 22, sub, anchor="end")
    return svg(1200, 94, "Abhishek Yadav · @abhskyd", body, False)
