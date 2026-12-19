#!/usr/bin/env python3
"""Draw barber-shop's icon: a barber pole running off the bottom of the frame,
on an abstract brick wall. Flat, in the same style as Unibrow's and Stache's
icons.

Or a cyclops fresh out of the chair, with a combed pompadour, crisp sideburns
and a striped barber cape.

Writes docs/icon.svg and docs/icon.png (512px) with rsvg-convert
(brew install librsvg).

    python3 scripts/icon.py            # the pole
    python3 scripts/icon.py cyclops    # the cyclops: docs/icon-cyclops.svg and .png
    python3 scripts/icon.py gif        # the pole spinning: docs/icon.gif (needs ffmpeg)
"""

import math
import random
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
STYLE = sys.argv[1] if len(sys.argv) > 1 else "pole"
SUFFIX = "" if STYLE in ("pole", "gif") else f"-{STYLE}"
SVG_OUT = ROOT / "docs" / f"icon{SUFFIX}.svg"
PNG_OUT = ROOT / "docs" / f"icon{SUFFIX}.png"

BG_TOP, BG_BOTTOM = "#b23a3a", "#6b1c22"
BG_STRIPE = "#ffffff"
SKIN = "#dfb08a"
SKIN_SHADE = "#cd9670"
MOLE = "#7a4a30"
HAIR = ["#3d2316", "#6b4a35", "#977254"]  # darkest to lightest
IRIS, PUPIL = "#d99a2b", "#111827"
CAPE, CAPE_RED, CAPE_BLUE = "#f4efe6", "#c73e3e", "#2f5f9e"
COMB = "#2f5f9e"

rng = random.Random(11)


def snip(x, y):
    """A clipped hair lying on the cape: a short, slightly bent strand."""
    a = rng.uniform(0, math.pi)
    L = rng.uniform(14, 24)
    dx, dy = math.cos(a) * L, math.sin(a) * L
    bx, by = -dy * 0.25, dx * 0.25
    return (
        f'<path d="M {x - dx:.1f},{y - dy:.1f} Q {x + bx:.1f},{y + by:.1f} {x + dx:.1f},{y + dy:.1f}" '
        f'stroke="{HAIR[0]}" stroke-width="8" stroke-linecap="round" fill="none"/>'
    )


def bezier(p0, p1, p2, p3, n):
    pts = []
    for i in range(n + 1):
        t = i / n
        u = 1 - t
        pts.append((
            u**3 * p0[0] + 3 * u * u * t * p1[0] + 3 * u * t * t * p2[0] + t**3 * p3[0],
            u**3 * p0[1] + 3 * u * u * t * p1[1] + 3 * u * t * t * p2[1] + t**3 * p3[1],
        ))
    return pts


def fur(pts, outward, color, length=(12, 24), width=6):
    """Short strands along an edge; outward is +1 for up, -1 for down."""
    out = []
    for i, (x, y) in enumerate(pts):
        a = pts[max(i - 1, 0)]
        b = pts[min(i + 1, len(pts) - 1)]
        tx, ty = b[0] - a[0], b[1] - a[1]
        d = math.hypot(tx, ty) or 1
        nx, ny = ty / d, -tx / d
        if (ny < 0) != (outward > 0):
            nx, ny = -nx, -ny
        lean = rng.uniform(-0.2, 0.2)
        c, s_ = math.cos(lean), math.sin(lean)
        nx, ny = nx * c - ny * s_, nx * s_ + ny * c
        L = rng.uniform(*length)
        out.append(
            f'<line x1="{x - nx * 6:.1f}" y1="{y - ny * 6:.1f}" x2="{x + nx * L:.1f}" y2="{y + ny * L:.1f}" '
            f'stroke="{color}" stroke-width="{width}" stroke-linecap="round"/>'
        )
    return "\n      ".join(out)


# The hairline: the light layer's lower edge, furred like the brow and the stache.
hairline = (
    bezier((888, 490), (850, 430), (800, 400), (720, 392), 8)
    + bezier((720, 392), (600, 380), (420, 384), (300, 412), 22)[1:]
    + bezier((300, 412), (220, 430), (170, 460), (136, 494), 8)[1:]
)

snips = "\n    ".join(
    snip(x, y) for x, y in [(300, 975), (372, 1000), (655, 982), (735, 1004), (440, 1010), (590, 1012)]
)

# Comb teeth, drawn in the comb's own space (0..300 wide), hanging down.
teeth = "".join(
    f'<rect x="{12 + i * 16}" y="34" width="8" height="{40 if i % 2 else 52}" rx="4" fill="{COMB}"/>'
    for i in range(18)
)

face = f"""
    <rect width="1024" height="1024" fill="url(#bg)"/>
    <!-- Barber-pole stripes, faint -->
    <g opacity="0.07" fill="{BG_STRIPE}">
      {"".join(f'<rect x="{-1024 + i * 150}" y="-200" width="70" height="1600" transform="rotate(-35 512 512)"/>' for i in range(16))}
    </g>
    <!-- Head: a dome on top, flaring out toward the bottom -->
    <path d="M -20,1044 C 80,820 118,660 126,540 C 136,330 300,250 512,250
             C 724,250 888,330 898,540 C 906,660 944,820 1044,1044 Z" fill="{SKIN}"/>
    <!-- Ears -->
    <ellipse cx="118" cy="610" rx="44" ry="70" fill="{SKIN_SHADE}"/>
    <ellipse cx="906" cy="610" rx="44" ry="70" fill="{SKIN_SHADE}"/>
    <!-- Sideburns: freshly squared off -->
    <path d="M 128,470 L 210,440 L 214,640 L 136,640 C 128,580 126,520 128,470 Z" fill="{HAIR[0]}"/>
    <path d="M 896,470 L 814,440 L 810,640 L 888,640 C 896,580 898,520 896,470 Z" fill="{HAIR[0]}"/>
    <!-- Pompadour: back layers lighter, like the brow and the stache -->
    <path d="M 132,500 C 110,330 220,190 420,150 C 560,122 740,128 840,200
             C 910,250 920,380 892,500 C 850,430 800,400 720,392
             C 600,380 420,384 300,412 C 220,430 170,460 132,500 Z" fill="{HAIR[2]}"/>
    <path d="M 132,474 C 116,320 226,186 420,146 C 560,118 730,118 836,186
             C 900,230 912,350 888,470 C 846,404 796,376 716,368
             C 600,356 420,362 300,388 C 220,406 170,436 132,474 Z" fill="{HAIR[1]}" transform="translate(0 -26)"/>
    <path d="M 132,440 C 124,300 236,190 420,152 C 560,124 760,104 880,168
             C 936,198 958,250 940,300 C 900,250 840,240 780,262
             C 700,292 560,316 420,330 C 300,342 200,380 132,440 Z" fill="{HAIR[0]}" transform="translate(0 -40)"/>
    {fur(hairline, -1, HAIR[2])}
    <!-- Comb grooves, lighter, following the sweep -->
    <g fill="none" stroke="{HAIR[1]}" stroke-width="9" stroke-linecap="round">
      <path d="M 190,340 C 280,250 420,190 600,170 C 720,158 820,160 880,190"/>
      <path d="M 230,320 C 330,250 460,215 620,200 C 720,192 800,196 850,212"/>
      <path d="M 300,290 C 400,236 520,214 650,212"/>
    </g>
    <!-- Comb, tucked in the pompadour -->
    <g transform="translate(560 148) rotate(-14)">
      <rect x="0" y="0" width="300" height="42" rx="14" fill="{COMB}"/>
      {teeth}
      <rect x="10" y="9" width="280" height="6" rx="3" fill="#5b86c2"/>
    </g>
    <!-- Eye: the whole thing this time -->
    <circle cx="512" cy="610" r="196" fill="#fff"/>
    <circle cx="512" cy="626" r="120" fill="{IRIS}"/>
    <circle cx="512" cy="640" r="66" fill="{PUPIL}"/>
    <circle cx="540" cy="666" r="20" fill="#fff"/>
    <!-- Freckles -->
    <ellipse cx="236" cy="760" rx="15" ry="13" fill="{MOLE}"/>
    <ellipse cx="800" cy="780" rx="13" ry="11" fill="{MOLE}"/>
    <ellipse cx="830" cy="752" rx="9" ry="8" fill="{MOLE}"/>
    <!-- Barber cape: striped, with snipped hair on it -->
    <g clip-path="url(#cape)">
      <rect x="-20" y="880" width="1064" height="200" fill="{CAPE}"/>
      <g transform="rotate(-35 512 960)">
        {"".join(f'<rect x="{-400 + i * 120}" y="600" width="40" height="800" fill="{CAPE_RED if i % 2 else CAPE_BLUE}"/>' for i in range(18))}
      </g>
    </g>
    <path d="M 60,936 C 220,884 380,872 512,872 C 644,872 804,884 964,936"
          fill="none" stroke="{CAPE}" stroke-width="30" stroke-linecap="round"/>
    {snips}"""

# The pole: a tube of spiralling stripes between two chrome caps, flat like the cyclopes.
CHROME, CHROME_DARK = "#c9ced6", "#8d96a3"
TUBE_L, TUBE_R, TUBE_TOP, TUBE_BOTTOM = 372, 652, 262, 790
TUBE_W = TUBE_R - TUBE_L
# Where the top dome lands in the frame, and how much the pole is blown up.
POLE_TOP, POLE_SCALE = 140, 1.6
# Stripe thicknesses, coloured and white, and how far a stripe drops per
# unit across the tube.
BAND, GAP_BAND, SLANT = 84, 84, 0.62
# Nudges the stripes up (negative) so the red at the bottom edge shows more.
STRIPE_SHIFT = -30


def stripe(y, h, color):
    """One stripe across the tube: slanted, and bowed so the tube reads round."""
    drop = TUBE_W * SLANT
    bow = 22
    return (
        f'<path d="M {TUBE_L},{y} Q {TUBE_L + TUBE_W / 2},{y + drop / 2 + bow} {TUBE_R},{y + drop} '
        f'L {TUBE_R},{y + drop + h} Q {TUBE_L + TUBE_W / 2},{y + drop / 2 + bow + h} {TUBE_L},{y + h} Z" '
        f'fill="{color}"/>'
    )


# One red and one blue stripe, with their white gaps: after this far the
# pattern repeats, so the animation loops after moving the stripes this much.
PERIOD = 2 * (BAND + GAP_BAND)


def stripes(shift):
    """The tube is white underneath, so only the red and blue stripes are drawn."""
    start = TUBE_TOP - 260 + shift
    # Keep the colours anchored to the pattern, not to the first stripe drawn.
    k = math.floor((start - (TUBE_TOP - 260)) / PERIOD)
    start -= k * PERIOD
    return "\n        ".join(
        stripe(start + i * (BAND + GAP_BAND), BAND, CAPE_BLUE if i % 2 else CAPE_RED)
        for i in range(-2, int((TUBE_BOTTOM + 60 - start) / (BAND + GAP_BAND)) + 1)
    )

# A brick wall, abstractly: a plain wall colour with a few clusters of bricks
# picked out in a darker tone, the way cartoons hint at a wall.
WALL_TOP, WALL_BOTTOM = "#9a4a3a", "#5c241d"
BRICK = "#000"
BRICK_W, BRICK_H, GAP = 150, 60, 14
# Each cluster: its top-left corner, then (row, column, width in bricks) for
# each brick, with odd rows shifted half a brick.
CLUSTERS = [
    ((40, 150), [(0, 0, 1), (0, 1, 1), (1, 0, 1)]),
    ((690, 330), [(0, 1, 1), (1, 0, 1), (1, 1, 1), (2, 1, 1)]),
    ((70, 700), [(0, 0, 1), (1, 0, 1), (1, 1, 1)]),
    ((760, 840), [(0, 0, 1), (1, 0, 1)]),
]


def wall():
    out = []
    for (x0, y0), bricks in CLUSTERS:
        for row, col, w in bricks:
            x = x0 + col * (BRICK_W + GAP) - (row % 2) * (BRICK_W + GAP) // 2
            y = y0 + row * (BRICK_H + GAP)
            out.append(
                f'<rect x="{x}" y="{y}" width="{w * BRICK_W + (w - 1) * GAP}" height="{BRICK_H}" '
                f'rx="10" fill="{BRICK}" opacity="0.14"/>'
            )
    return "\n    ".join(out)


def pole(shift=STRIPE_SHIFT):
    return f"""
    <rect width="1024" height="1024" fill="url(#bg)"/>
    {wall()}
    <!-- Blown up so the tube runs off the bottom -->
    <g transform="translate(512 {POLE_TOP}) scale({POLE_SCALE}) translate(-512 -160)">
    <!-- Finial -->
    <circle cx="512" cy="132" r="36" fill="{CHROME}"/>
    <!-- Top cap: a dome, then a collar -->
    <path d="M 332,236 C 332,180 420,160 512,160 C 604,160 692,180 692,236 Z" fill="{CHROME}"/>
    <rect x="342" y="232" width="340" height="34" rx="10" fill="{CHROME_DARK}"/>
    <!-- Glass tube -->
    <g clip-path="url(#tube)">
      <rect x="{TUBE_L}" y="{TUBE_TOP}" width="{TUBE_W}" height="{TUBE_BOTTOM - TUBE_TOP}" fill="{CAPE}"/>
      {stripes(shift)}
    </g>
    <!-- Bottom cap: a collar, then a dome -->
    <rect x="342" y="{TUBE_BOTTOM - 4}" width="340" height="34" rx="10" fill="{CHROME_DARK}"/>
    <path d="M 332,{TUBE_BOTTOM + 26} C 332,{TUBE_BOTTOM + 82} 420,{TUBE_BOTTOM + 102} 512,{TUBE_BOTTOM + 102}
             C 604,{TUBE_BOTTOM + 102} 692,{TUBE_BOTTOM + 82} 692,{TUBE_BOTTOM + 26} Z" fill="{CHROME}"/>
    <circle cx="512" cy="{TUBE_BOTTOM + 128} " r="30" fill="{CHROME}"/>
    </g>"""


# macOS icon grid: an 824pt rounded square inside the 1024 canvas.
def icon_svg(face, bg_top, bg_bottom):
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1024 1024" width="1024" height="1024">
  <defs>
    <linearGradient id="bg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0" stop-color="{bg_top}"/>
      <stop offset="1" stop-color="{bg_bottom}"/>
    </linearGradient>
    <clipPath id="squircle">
      <rect x="100" y="100" width="824" height="824" rx="185" ry="185"/>
    </clipPath>
    <clipPath id="cape">
      <path d="M -20,1044 L -20,1000 C 120,920 340,880 512,880 C 684,880 904,920 1044,1000 L 1044,1044 Z"/>
    </clipPath>
    <clipPath id="tube">
      <rect x="{TUBE_L}" y="{TUBE_TOP}" width="{TUBE_W}" height="{TUBE_BOTTOM - TUBE_TOP}"/>
    </clipPath>
    <filter id="shadow" x="-20%" y="-20%" width="140%" height="140%">
      <feGaussianBlur in="SourceAlpha" stdDeviation="10"/>
      <feOffset dy="10"/>
      <feComponentTransfer><feFuncA type="linear" slope="0.3"/></feComponentTransfer>
    </filter>
  </defs>
  <rect x="100" y="100" width="824" height="824" rx="185" ry="185" filter="url(#shadow)"/>
  <g clip-path="url(#squircle)">
    <g transform="translate(100 100) scale({824 / 1024})">{face}
    </g>
  </g>
</svg>
"""



def render(svg, png, size=512):
    subprocess.run(["rsvg-convert", "-w", str(size), "-h", str(size), "-o", str(png), str(svg)], check=True)


SVG_OUT.parent.mkdir(parents=True, exist_ok=True)

if STYLE == "gif":
    # The stripes climb one full pattern, like a pole turning, then loop.
    FRAMES, FPS = 90, 20
    GIF_OUT = ROOT / "docs" / "icon.gif"
    with tempfile.TemporaryDirectory() as tmp:
        for f in range(FRAMES):
            frame_svg = Path(tmp) / f"{f:03d}.svg"
            frame_svg.write_text(icon_svg(pole(STRIPE_SHIFT - PERIOD * f / FRAMES), WALL_TOP, WALL_BOTTOM))
            render(frame_svg, Path(tmp) / f"{f:03d}.png")
        # GIF transparency is all or nothing, so the soft drop shadow is left out
        # and the corners outside the rounded square are fully transparent.
        subprocess.run(
            [
                "ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS),
                "-i", str(Path(tmp) / "%03d.png"),
                "-filter_complex",
                "[0:v]split[a][b];[a]palettegen=reserve_transparent=1:stats_mode=full[p];"
                "[b][p]paletteuse=dither=none:alpha_threshold=128",
                "-loop", "0", str(GIF_OUT),
            ],
            check=True,
        )
    print(f"Wrote {GIF_OUT.relative_to(ROOT)}")
else:
    if STYLE == "pole":
        SVG_OUT.write_text(icon_svg(pole(), WALL_TOP, WALL_BOTTOM))
    else:
        SVG_OUT.write_text(icon_svg(face, BG_TOP, BG_BOTTOM))
    render(SVG_OUT, PNG_OUT)
    print(f"Wrote {SVG_OUT.relative_to(ROOT)} and {PNG_OUT.relative_to(ROOT)}")
