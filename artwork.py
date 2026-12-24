"""Small, deterministic SVG illustrations for the personal site."""
from math import cos, pi, sin, tau

MARK = """<svg width="46" height="32" viewBox="0 0 46 32" aria-hidden="true"
fill="currentColor"><path d="M0 3h6v20h7v6H0zM10 3h6l6 10 6-10h6v26h-6V13l-6 10-6-10v6h-6z"/></svg>"""

ARROW = """<svg width="16" height="16" viewBox="0 0 16 16" aria-hidden="true" fill="none"
stroke="currentColor" stroke-width="1.55"><path d="M3 13 L13 3 M3 3h10v10"/></svg>"""


def drawing(viewbox, paths, weight=1, *, size=None):
    dimensions = f' width="{size[0]}" height="{size[1]}"' if size else ""
    return (f'<svg viewBox="{viewbox}"{dimensions} aria-hidden="true" fill="none" '
            f'stroke="currentColor" stroke-width="{weight}">{"".join(paths)}</svg>')


def orbit():
    # A continuous family of ellipses following a figure eight.
    rings = []
    for i in range(116):
        angle = tau * i / 116
        x = 260 + 146 * cos(angle)
        y = 168 + 58 * sin(2 * angle + .3)
        tilt = 42 * sin(angle + .4) + 10
        rings.append(f'<ellipse transform="translate({x:.1f} {y:.1f}) rotate({tilt:.1f})" '
                     f'rx="{81+17*cos(angle):.1f}" ry="{81+34*sin(angle+.3):.1f}"/>')
    return drawing("32 4 478 332", rings, .94)


def research_art(area):
    if area == "Omni":
        lines = [f'<ellipse cx="36" cy="30" rx="28" ry="12" transform="rotate({angle} 36 30)"/>'
                 for angle in range(0, 180, 15)]
    elif area == "Agent":
        lines = [f'<path d="M3 30 C28 30 24 {y} 46 {y} H69"/>'
                 for y in range(6, 55, 6)]
    elif area == "Next":
        lines = [f'<path d="M2 30 C20 {y} 52 {60-y} 70 30"/>'
                 for y in range(-54, 115, 14)]
    else:
        raise ValueError(area)
    return drawing("0 0 72 60", lines, 1.3, size=(72, 60))


def cover_art(key):
    if key == "infer":
        # Two fans of curves form a narrow waist.
        lines = [f'<path d="M-2 {i*3+12} C94 {i*3+12} 92 {152-i*3} 202 {152-i*3}"/>'
                 for i in range(46)]
        return drawing("0 0 200 161", lines, 1.04)
    if key == "panorama":
        planes = [f'<path transform="translate(0 {i*6.6:.1f})" '
                  'd="M12 41 100 5 188 41 100 77Z" fill="var(--cover)"/>'
                  for i in range(13)]
        return drawing("0 0 200 161", planes, 1.5)
    if key == "shopping":
        # A stack of offset paper bags.
        bags = [f'<g transform="translate({i*6} {-i*4})" fill="var(--cover)">'
                '<path d="M53 89V61a20 20 0 0 1 40 0v28" fill="none"/>'
                '<path d="M24 66H122L130 154H16Z"/></g>'
                for i in reversed(range(10))]
        return drawing("0 0 200 161", bags, 2.6)
    if key == "reorganize":
        tiles = []
        for row in range(4):
            for col in range(4):
                x, y = 48 + col * 35, 28 + row * 35
                tilt = (row + (3-col)) ** 2 * 2.8
                tiles.append(f'<rect transform="translate({x} {y}) rotate({tilt:.1f})" '
                             'x="-14" y="-14" width="28" height="28" fill="currentColor"/>')
        return drawing("0 0 200 161", tiles, 0)
    if key == "aesthetic":
        petals = [f'<ellipse transform="rotate({angle} 100 82)" cx="100" cy="82" '
                  'rx="28" ry="77"/>' for angle in range(0, 180, 4)]
        return drawing("0 0 200 161", petals, 1.1)
    if key == "notes":
        dots = []
        for i in range(460):
            a = i * pi * (3 - 5 ** .5)
            radius = 3.5 * i ** .5
            x, y = 100 + radius * cos(a), 81 + radius * sin(a)
            dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{.6+i/265:.1f}" fill="currentColor"/>')
        return drawing("0 0 200 161", dots, 0)
    raise ValueError(key)
