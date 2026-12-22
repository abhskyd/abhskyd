from math import ceil, log1p, sqrt
from visual import C, V, W, M, G, T, box, dot, group, path, sin, stars, svg, txt

COLORS = [C, V, "#518aff", G, "#f9bc7a", "#e2e8ff"]


def header(number, title, tag):
    return (
        txt(44, 55, f"SYS / {number:02}", 18, C)
        + txt(183, 57, title, 32, W, False, True, -1)
        + txt(1156, 54, tag, 17, M, anchor="end")
        + path("M44 85H1156", "#23314c")
    )


def terminal(data):
    body = header(1, "Identity core", "SHELL   /   01")
    body += dot(1137, 130, 6, G, 'class="blink"')
    lines = [
        ("init", "NEXUS 1.0   /   profile loaded"),
        ("whoami", "Abhishek Yadav   ·   @abhskyd"),
        ("focus", "Terminal interfaces  /  developer tools"),
        (
            "ls",
            "   ".join(p["name"] for p in data["projects"])
            or "No featured repositories",
        ),
        ("source", data["scope"]),
    ]
    for i, (cmd, val) in enumerate(lines):
        y = 143 + i * 48
        body += (
            f'<g class="boot" style="animation-delay:{i * 0.18}s">'
            + txt(46, y, "❯ " + cmd, 23, C)
            + txt(230, y, val, 23, W)
            + "</g>"
        )
    body += (
        txt(45, 391, "~/nexus $", 24, V)
        + '<g class="cursor">'
        + box(193, 368, 13, 26, 1, C, C)
        + "</g>"
    )
    return svg(1200, 432, "Terminal / Abhishek Yadav", body)


def matrix(data):
    out = header(2, "Technology matrix", "PROJECT TOOLCHAINS")
    names = ["Terminal UI", "Web platform", "Distribution"]
    for i, p in enumerate(data["projects"]):
        j = ["layers", "shell", "cube"].index(p["art"])
        x = 44 + i * 376
        out += box(x, 117, 359, 260, 18)
        inner = dot(0, 0, 61, "url(#mist)")
        for a in [0, 60, 120]:
            inner += f'<ellipse rx="68" ry="24" fill="none" stroke="{COLORS[j]}" stroke-opacity=".5" transform="rotate({a})"/>'
        inner += dot(68, 0, 5, W) + dot(-34, 59, 4, COLORS[j])
        symbol = ["//", ">_", "{}"][j]
        out += group(
            x + 179,
            204,
            '<g class="spin">'
            + inner
            + "</g>"
            + txt(0, 8, symbol, 21, W, anchor="middle"),
        )
        out += txt(x + 179, 304, names[j], 28, W, False, True, anchor="middle")
        out += txt(
            x + 179,
            344,
            " · ".join(p["stack"]),
            19 if j != 1 else 18,
            COLORS[j] if j != 2 else "#8dbbff",
            False,
            anchor="middle",
        )
    return svg(1200, 412, "Technology matrix", out)


def art(kind):
    out = dot(0, 0, 194, "url(#mist)")
    if kind == "layers":
        for i in [3, 2, 1, 0]:
            shape = "M-128 0 0 -57 128 0 0 57Z"
            layer = f'<path d="{shape}" fill="#0a1329" stroke="url(#ice)" stroke-width="2"/>'
            layer += path("M-98 0 0-44 98 0 0 44Z", "#34538b") + path(
                "M-65 0 0-29 65 0 0 29Z",
                C,
                1.6,
                'class="flow" stroke-dasharray="68 32"',
            )
            layer += dot(0, 0, 6, C)
            out += group(0, i * 26 - 39, layer)
    elif kind == "shell":
        for j in range(35):
            points = [
                (
                    i - 140,
                    1.6 * (j - 17) + 50 * sin(i * 0.025 + j * 0.12) * sin(i * T / 560),
                )
                for i in range(0, 281, 5)
            ]
            out += path(
                "M" + " ".join(f"{x} {y:.1f}" for x, y in points), "url(#ice)", 1.1
            )
        out += box(-52, -46, 104, 92, 20, "#080e22", "#a8b6ff") + txt(
            0, 15, ">_", 48, W, anchor="middle"
        )
    else:
        for j in range(9):
            s = 1 - 0.09 * j
            d = "M0-106 95-53V53L0 106 -95 53V-53ZM-95-53 0 0 95-53M0 0V106"
            out += group(0, 0, path(d, "url(#ice)", 1.8), "scale(" + str(s) + ")")
    return out


def project(p, i):
    body = stars(190, 1200, 290) + group(979, 143, art(p["art"]))
    body += txt(43, 52, f"0{i}   /   " + p["name"], 19, C) + txt(
        42, 125, p["title"], 53, W, False, True, -2
    )
    body += txt(44, 174, p["architecture"], 25, M, False) + txt(
        45, 244, "   /   ".join(p["stack"]), 21, W
    )
    body += txt(765, 51, p["stat"] + "  ·  " + p["status"], 18, M, anchor="end")
    return svg(1200, 286, p["title"], body)


def city(d):
    live = d["live"]
    towers = d["towers"]
    n = max(4, ceil(sqrt(len(towers))))
    step = 468 / n
    peak = max((t["value"] for t in towers), default=1) or 1
    out = stars(650, 1200, 832) + header(
        4, "Contribution city", "DAILY VOLUME" if live else "COMMIT MAP"
    )
    label = (
        "active day   /   height by contributions"
        if live
        else "commit   /   height by lines changed"
    )
    out += txt(44, 128, "One tower per " + label + "   ·   log scale", 19, M)
    out += txt(1156, 129, f"{len(towers)} TOWERS", 19, C, anchor="end")
    plane = dot(0, 0, 630, "url(#mist)", 'transform="scale(1 .44)"')
    for i in range(0, n + 1):
        u = step * i
        plane += path(
            f"M{u} {(u - 468) * 0.4}l-468 187.2M{-u} {(u - 468) * 0.4}l468 187.2",
            "#396598",
            1.2,
            'opacity=".45"',
        )
    plane += path(
        "M-468 0 0 -187.2 468 0 0 187.2Z",
        "url(#ice)",
        2,
        'class="flow" stroke-dasharray="152 48"',
    )
    plane += path("M-468 9 0 196.2 468 9", "#324fcc", 2)
    for k, t in enumerate(towers):
        row, col = divmod(k, n)
        x = round((col - row) * step, 1)
        y = round((row + col + 1 - n) * step * 0.4, 1)
        ratio = log1p(t["value"]) / log1p(peak)
        h = round(12 + ratio * min(200, step * 3), 1)
        w = round(step * 0.76, 1)
        a = round(w * 0.4, 1)
        color = V if ratio < 0.36 else "#42a1ff" if ratio < 0.65 else C
        b = f'<path d="M{-w} 0 0 {a}V{a - h}L{-w} {-h}Z" fill="#142951" stroke="{color}" stroke-opacity=".75"/>'
        b += f'<path d="M{w} 0 0 {a}V{a - h}L{w} {-h}Z" fill="#0e112a" stroke="{color}" stroke-opacity=".7"/>'
        b += f'<path d="M{-w} {-h} 0 {-a - h} {w} {-h} 0 {a - h}Z" fill="{color}" fill-opacity="1" stroke="#d1fbff"/>'
        windows = ""
        for q in range(5, int(h) - 2, 6 if not live else 8):
            windows += f"M{-w * 0.91:.1f} {-q + 0.035 * w:.1f}l{w * 0.85:.1f} {a * 0.85:.1f}m{w * 0.12:.1f} 0l{w * 0.84:.1f} {-a * 0.84:.1f}"
        if windows:
            b += path(windows, color, 1.8, 'stroke-dasharray="4 3" opacity=".6"')
        if ratio > 0.55:
            b += path(f"M0 {-h}v-26", W) + dot(
                0, -h - 26, 14, "url(#flare)", 'class="blink"'
            )
        plane += group(x, y, b)
    out += group(600, 574, plane)
    out += txt(44, 807, d["scope"], 18, M) + txt(
        1157, 807, "LOW   ▪   ▪   ▪   HIGH", 18, C, anchor="end"
    )
    return svg(1200, 840, "Contribution city / " + d["scope"], out)


def plot(values, w, h):
    points = " ".join(
        f"{i * w / max(1, len(values) - 1):.1f} {h - v * h / (max(values) or 1):.1f}"
        for i, v in enumerate(values)
    )
    return (
        '<defs><linearGradient id="area" x2="0" y2="1"><stop stop-color="#00F5FF" stop-opacity=".48"/><stop offset="1" stop-color="#2563EB" stop-opacity=".03"/></linearGradient></defs>'
        + f'<path d="M0 {h}L{points}L{w} {h}Z" fill="url(#area)"/>'
        + path("M" + points, C, 2.5)
        + path(
            "M" + points,
            W,
            3,
            'class="trace" pathLength="1000" stroke-dasharray="48 952"',
        )
    )


def telemetry(d):
    live = d["live"]
    out = header(5, "Development telemetry", "PUBLIC REPOS" if live else "LOCAL GIT")
    cards = [
        (d["total"], d["unit"]),
        (d["active"], "Active days"),
        (d["count"], "Repositories"),
    ]
    if live:
        cards.extend([(d["stars"], "Stars"), (d["metrics"]["prs"], "Public PRs")])
    for i, (v, label) in enumerate(cards):
        width = 1125 / len(cards)
        x = 44 + i * width
        out += (
            box(x, 110, width - 14, 133)
            + txt(x + 22, 155, label, 22, M, False)
            + txt(x + 22, 216, v, 47, W, False, True)
        )
    out += box(44, 264, 571, 330) + box(631, 264, 525, 330)
    out += txt(
        68,
        313,
        "Contributions / 7 days" if live else "Commits / hour",
        25,
        W,
        False,
        True,
    )
    out += txt(585, 313, "PEAK " + str(max(d["series"])), 17, C, anchor="end")
    for i in range(4):
        out += path("M70 " + str(352 + i * 57) + "h513", "#26344b")
    out += group(70, 352, plot(d["series"], 513, 171))
    out += txt(69, 566, min(d["days"]), 18, M) + txt(
        585, 566, max(d["days"]), 18, M, anchor="end"
    )
    out += txt(
        659,
        313,
        "Primary language / repo" if live else "Source bytes / language",
        25,
        W,
        False,
        True,
    )
    total = sum(v["value"] for v in d["languages"])
    start = 0
    for i, v in enumerate(d["languages"]):
        pc = 100 * v["value"] / total
        out += dot(
            762,
            452,
            83,
            "none",
            f'stroke="{COLORS[i]}" transform="rotate(-90 762 452)" pathLength="100" stroke-width="22" stroke-dasharray="{pc} {100 - pc}" stroke-dashoffset="{-start}"',
        )
        start += pc
        y = 365 + i * 37
        out += (
            dot(885, y - 6, 6, COLORS[i])
            + txt(902, y, v["name"][:14], 18, W, False)
            + txt(1135, y, f"{pc:.1f}%", 17, M, anchor="end")
        )
    out += txt(762, 462, "MIX", 22, W, anchor="middle")
    out += txt(44, 640, d["scope"], 18, M)
    return svg(1200, 678, "Development telemetry / " + d["scope"], out)


def heatmap(d):
    live = d["live"]
    values = list(d["days"].values()) if live else d["series"]
    size = 20 if live else 44
    out = header(7, "Activity pulse", "365 DAYS" if live else "48 HOURS   /   IST")
    trail = []
    for i, v in enumerate(values):
        col, row = divmod(i, 7) if live else (i % 24, i // 24)
        x = 64 + col * size
        y = 128 + row * size
        shade = (
            [C, "#428eff", V][min(2, int(3 - 3 * v / max(values)))] if v else "#142036"
        )
        cell = box(x, y, size - 4, size - 4, 4, shade, shade)
        out += ('<g class="blink">' + cell + "</g>") if v else cell
        trail.append((x + (size - 4) // 2, y + (size - 4) // 2))
    if not live:
        trail = trail[:24] + trail[24:][::-1]
    else:
        trail = [
            p
            for i in range(0, len(trail), 7)
            for p in (trail[i : i + 7] if i % 2 == 0 else trail[i : i + 7][::-1])
        ]
    out += path(
        "M" + " ".join(f"{x} {y}" for x, y in trail),
        G,
        5,
        'class="trace" stroke-linecap="round" pathLength="1000" stroke-dasharray="18 982"',
    )
    out += txt(
        63,
        305,
        "Daily contributions   /   seven days per column"
        if live
        else "Hourly commits   /   one day per row",
        19,
        M,
    )
    out += txt(1138, 305, "PEAK  " + str(max(values)), 18, C, anchor="end")
    return svg(1200, 342, "Activity heatmap and animated path", out)


def compact_terminal(d):
    out = txt(30, 54, "01   /   IDENTITY CORE", 24, C)
    out += path("M30 77H570", "#344563")
    out += txt(30, 128, "$ whoami", 25, V)
    out += txt(30, 177, "Abhishek Yadav · @abhskyd", 29, W, False, True)
    out += txt(30, 245, "$ focus", 25, V)
    out += txt(30, 294, "Terminal UI  /  developer tools", 27, W, False)
    out += txt(30, 367, "$ source", 25, V)
    out += txt(
        30, 411, "GitHub calendar" if d["live"] else "Local Git snapshot", 27, W, False
    )
    out += txt(30, 454, min(d["days"]) + " → " + max(d["days"]), 23, M)
    out += (
        txt(30, 519, "~/nexus $", 24, C)
        + '<g class="cursor">'
        + box(175, 496, 13, 24, 1, C, C)
        + "</g>"
    )
    return svg(600, 556, "Identity core", out)


def compact_matrix(d):
    out = txt(30, 54, "02   /   TECHNOLOGY MATRIX", 24, C)
    for i, p in enumerate(d["projects"]):
        y = 90 + i * 136
        out += box(25, y, 550, 121, 16)
        orbit = dot(0, 0, 33, "none", f'stroke="{COLORS[i]}"') + dot(0, 33, 5, W)
        out += group(90, y + 60, '<g class="spin">' + orbit + "</g>")
        out += txt(155, y + 50, p["title"], 29, W, False, True)
        out += txt(155, y + 90, " · ".join(p["stack"]), 24, M, False)
    return svg(600, 106 + 136 * len(d["projects"]), "Technology matrix", out)


def compact_dashboard(d):
    out = txt(30, 54, "05   /   TELEMETRY", 24, C)
    out += txt(30, 139, d["total"], 62, W, False, True) + txt(
        565, 131, d["unit"], 26, W, False, anchor="end"
    )
    out += txt(
        30, 194, "7-day intervals" if d["live"] else "Hourly counts · IST", 24, M, False
    )
    out += group(30, 230, plot(d["series"], 535, 145))
    out += txt(30, 419, min(d["days"]), 22, M) + txt(
        565, 419, max(d["days"]), 22, M, anchor="end"
    )
    out += path("M30 462H570", "#344563")
    out += txt(
        30,
        518,
        "Primary language per repo" if d["live"] else "Source bytes by language",
        28,
        W,
        False,
        True,
    )
    total = sum(v["value"] for v in d["languages"])
    for i, v in enumerate(d["languages"]):
        y = 581 + i * 53
        pct = 100 * v["value"] / total
        out += dot(41, y - 8, 8, COLORS[i]) + txt(70, y, v["name"][:20], 25, W, False)
        out += txt(565, y, f"{pct:.1f}%", 24, M, anchor="end")
    return svg(600, 579 + 53 * len(d["languages"]), "Development telemetry", out)
