#!/usr/bin/env python3
"""Build connected GitHub README section illustrations.

All connector routes are drawn in the SAME SVG coordinate space as their cards.
No dependent multi-image spacing, no inline image seams and no runtime assets.
Uses HANCORE-inspired MIT-licensed source card frames from this repository.
"""
from __future__ import annotations

import base64
import xml.etree.ElementTree as ET
from pathlib import Path
from xml.sax.saxutils import escape

from build_stats import FONT_DISPLAY, FONT_MONO, FONT_SANS, font_styles

ROOT = Path(__file__).resolve().parents[1]
DEST = ROOT / "assets"
DEST.mkdir(exist_ok=True)
SRC = {
    "main": [
        "source/feature-pocketmc", "source/feature-msm", "source/feature-folderpainter",
        "source/info-0",
    ],
    "gallery": [
        "source/gallery-soundshift", "source/gallery-studysage",
        "source/gallery-serverpulse", "source/info-small-0",
        "source/info-pocketmc-platforms", "source/info-skyblock",
        "source/info-skillwise", "source/info-campus", "source/archive",
    ],
    "hackathon": [
        "assets/hackathon-schemesetu", "assets/hackathon-ecospot", "source/closing",
    ],
}
THEMES = {
    "dark": ("#48525b", "#df6124"),
    "light": ("#8d969b", "#c34f1b"),
}
XML_NS = "http://www.w3.org/2000/svg"

PROJECT_ART = {
    'feature-pocketmc': 'pocketmc', 'feature-msm': 'msm',
    'feature-folderpainter': 'folderpainter', 'gallery-soundshift': 'soundshift',
    'gallery-studysage': 'studysage', 'feature-studysage': 'studysage', 'gallery-gitfetch': 'gitfetch',
    'gallery-skillwise': 'skillwise', 'gallery-serverpulse': 'serverpulse',
    'hackathon-schemesetu': 'schemesetu', 'hackathon-ecospot': 'ecospot',
}


def bitmap(path: Path, x, y, width, height, fit='slice') -> str:
    data = base64.b64encode(path.read_bytes()).decode('ascii')
    # Inline data keeps the illustration self-contained when GitHub loads it
    # as an image; nested network requests are not required.
    mime = 'image/jpeg' if path.suffix == '.jpg' else 'image/png'
    return (f'<image x="{x}" y="{y}" width="{width}" height="{height}" '
            f'preserveAspectRatio="xMidYMid {fit}" href="data:{mime};base64,{data}"/>')


HACKATHON_META = {
    'hackathon-schemesetu': (
        'SchemeSetu',
        'SIH · PROBLEM 26092',
        ['Next.js', 'TypeScript', 'React'],
    ),
    'hackathon-ecospot': (
        'EcoSpot',
        "HACKOUT '26 · DA-IICT",
        ['React', 'TypeScript', 'FastAPI'],
    ),
}


def hackathon_footer(slug: str, theme: str) -> str:
    title, event_label, stack = HACKATHON_META[slug]
    dark = theme == 'dark'
    ink = '#e8e3d9' if dark else '#242b31'
    border = '#353a3d' if dark else '#b9c0c1'
    accent = THEMES[theme][1]
    event_bg, event_stroke = ('#2a1d17', '#6a3921') if dark else ('#fceee5', '#e4bda6')
    chip_bg, chip_stroke, chip_ink = (
        ('#111416', '#2f3539', '#b8c0c7') if dark
        else ('#e6e8e5', '#c3c9ca', '#3e4a52')
    )
    parts = [
        f'<path d="M33 388.5H711" stroke="{border}" stroke-width="1" fill="none"/>',
        f'<text x="48" y="440" font-family="{FONT_DISPLAY}" font-size="38" '
        f'font-weight="700" letter-spacing="-0.6" fill="{ink}">{escape(title)}</text>',
    ]
    event_w = round(len(event_label) * 12.1 + 34)
    event_x = 696 - event_w
    parts.append(
        f'<rect x="{event_x}" y="408" width="{event_w}" height="40" rx="6" '
        f'fill="{event_bg}" stroke="{event_stroke}" stroke-width="1.5"/>'
        f'<text x="{event_x + event_w / 2:.1f}" y="434.5" text-anchor="middle" '
        f'font-family="{FONT_MONO}" font-size="18.5" font-weight="700" '
        f'letter-spacing="0.6" fill="{accent}">{escape(event_label)}</text>'
    )
    cx = 48
    for tag in stack:
        cw = round(len(tag) * 12.2 + 30)
        parts.append(
            f'<rect x="{cx}" y="464" width="{cw}" height="38" rx="6" '
            f'fill="{chip_bg}" stroke="{chip_stroke}" stroke-width="1.2"/>'
            f'<text x="{cx + cw / 2:.1f}" y="490" text-anchor="middle" '
            f'font-family="{FONT_MONO}" font-size="19.5" font-weight="500" '
            f'letter-spacing="0.1" fill="{chip_ink}">{escape(tag)}</text>'
        )
        cx += cw + 10
    parts.append(
        f'<path d="M632 483H680M670 473L680 483L670 493" stroke="{accent}" '
        f'stroke-width="2.6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    )
    return ''.join(parts)


def project_cover(raw: str, name: str, theme: str = 'dark') -> str:
    base_name = name.split('/')[-1]
    slug = PROJECT_ART.get(base_name)
    if not slug:
        return raw
    # Preserve fine logo edges and UI detail from the full-resolution artwork.
    # Delivery JPEG thumbnails introduce avoidable resize/compression loss.
    path = DEST / 'project-art' / f'{slug}.png'
    if not path.exists():
        raise FileNotFoundError(f'Missing project cover: {path}')
    root = ET.fromstring(f'<svg xmlns="{XML_NS}">{raw}</svg>')
    ET.register_namespace('', XML_NS)
    # Preserve the original chamfered frame and its shadow; replace only
    # the invented interface art inside the card.
    defs = [e for e in root if e.tag.endswith('defs')]
    frames = [e for e in root if e.tag.endswith('path')][:2]
    labels = []
    if base_name.startswith('feature-'):
        bounds = (32, 35, 560, 548)
        labels = [e for e in root if e.tag.endswith('text') and e.get('y') == '636']
    elif base_name.startswith('gallery-'):
        bounds = (32, 24, 560, 325)
        labels = [e for e in root if e.tag.endswith('text') and e.get('y') in ('402', '444')]
    else:
        bounds = (33, 92, 678, 296)
        if base_name in HACKATHON_META:
            taller = 'M24 83H720V498L697 523H24Z'
            for frame in frames:
                frame.set('d', taller)
    result = ''.join(ET.tostring(e, encoding='unicode') for e in defs + frames)
    if slug == 'studysage' and base_name.startswith('gallery-'):
        result += '<rect x="32" y="24" width="560" height="325" fill="#f1f7fb"/>'
        result += bitmap(path, 267, 24, 325, 325, 'meet')
        result += ('<g font-family="DejaVu Sans,Arial,sans-serif" fill="#26334d">'
                   '<text x="53" y="144" font-size="47" font-weight="700">Study</text>'
                   '<text x="53" y="198" font-size="47" font-weight="700">Sage</text>'
                   '<text x="53" y="250" font-size="21">AI note assistant</text></g>')
    else:
        result += bitmap(path, *bounds)
    if base_name in HACKATHON_META:
        result += hackathon_footer(base_name, theme)
    else:
        result += ''.join(ET.tostring(e, encoding='unicode') for e in labels)
    return result


def route(d: str, color: str) -> str:
    return f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.5" stroke-linejoin="round"/>'


def node(x: int, y: int, color: str) -> str:
    return f'<rect x="{x - 3}" y="{y - 3}" width="6" height="6" fill="{color}"/>'


def connection_details(group: str, theme: str) -> str:
    """Bright signals and small terminal caps, scaled to the displayed cards.

    Adapted from HANCORE's folio_connections.py: 3.5-unit signals and
    3-unit terminals on a 624-unit card displayed at 248 pixels.
    Draw after the cards so terminal caps stay visible on their borders.
    """
    ink = '#e8e3d9' if theme == 'dark' else '#41474d'
    scale = 248 / 624
    caps = []

    def cap(x, y):
        caps.append(f'M{x - 11 * scale:.3f} {y:.3f}H{x + 11 * scale:.3f}')

    if group == 'main':
        signals = 'M186 30H208M536 30H558M372 39V47'
        for x in (124, 372, 620):
            cap(x, 45 + 16 * scale)
            cap(x, 45 + 668 * scale)
        cap(372, 366 + 16 * scale)
        cap(372, 366 + 160 * scale)
    elif group == 'gallery':
        signals = ('M186 30H208M536 30H558M372 35V42'
                   'M124 241V249M372 241V249M620 241V249'
                   'M186 262H208M536 262H558M186 377H208M536 377H558M372 497V505')
        for x in (124, 372, 620):
            cap(x, 42 + 16 * scale)
            cap(x, 42 + 460 * scale)
        for x in (124, 372, 620):
            cap(x, 281 + 16 * scale)
            cap(x, 281 + 160 * scale)
        for x in (248, 496):
            cap(x, 396 + 16 * scale)
            cap(x, 396 + 160 * scale)
        cap(372, 512 + 16 * scale)
    else:
        signals = 'M186 35V49M558 35V49M248 305H270M474 305H496M372 314V321'
        for x in (186, 558):
            cap(x, 20 + 83 * .5)
            cap(x, 20 + 523 * .5)
        cap(372, 327 + 16 * scale)
    return (
        f'<g aria-label="Decorative connector signals and terminals">'
        f'<path d="{signals}" fill="none" stroke="{ink}" stroke-width="{3.5 * scale:.3f}"/>'
        f'<path d="{"".join(caps)}" fill="none" stroke="{ink}" stroke-width="{3 * scale:.3f}"/>'
        '</g>'
    )


COMPACT_GALLERY_CARDS = {
    'source/info-small-0',
    'source/info-pocketmc-platforms',
    'source/info-skyblock',
    'source/info-skillwise',
    'source/info-campus',
    'source/archive',
}


def style_compact_card(raw: str, name: str, theme: str) -> str:
    root = ET.fromstring(f'<svg xmlns="{XML_NS}">{raw}</svg>')
    ET.register_namespace('', XML_NS)
    accent = THEMES[theme][1]
    extra = []
    for text in root:
        if not text.tag.endswith('text'):
            continue
        label = ''.join(text.itertext()).strip()
        if text.get('y') == '72':
            text.set('font-family', FONT_DISPLAY)
            text.set('font-size', '33')
            text.set('font-weight', '700')
            text.set('letter-spacing', '-0.4')
            text.set('y', '78')
            if name == 'source/archive':
                text.set('fill', accent)
        elif text.get('y') == '126':
            text.set('font-family', FONT_SANS)
            text.set('font-size', '25')
            text.set('font-weight', '500')
            text.set('y', '121')
            if name == 'source/archive' and label.endswith('→'):
                text.text = label.rstrip('→').strip()
                text.set('x', '298')
                extra.append(
                    f'<path d="M462 113H486M479 106L486 113L479 120" stroke="{accent}" '
                    f'stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                )
    return ''.join(ET.tostring(e, encoding='unicode') for e in root) + ''.join(extra)


def embed(name: str, theme: str, x: int, y: int,
          width: float, height: float, view_box: str,
          strip_hack_routes: bool = False) -> str:
    path = ROOT / f"{name}-{theme}.svg"
    raw = path.read_text(encoding="utf-8")
    raw = raw[raw.index(">") + 1:].rstrip()
    raw = raw.rsplit("</svg>", 1)[0]
    if name in COMPACT_GALLERY_CARDS:
        raw = style_compact_card(raw, name, theme)
    if name in ('source/info-0', 'source/closing'):
        root = ET.fromstring(f'<svg xmlns="{XML_NS}">{raw}</svg>')
        accent = THEMES[theme][1]
        for text in root:
            if not text.tag.endswith('text'):
                continue
            if text.text == 'DS Labs':
                text.set('font-family', 'IBM Plex Mono, DejaVu Sans Mono, monospace')
                text.set('font-size', '50'); text.set('font-weight', '700')
                text.set('letter-spacing', '2'); text.set('fill', accent)
                text.set('y', '78')
            elif name == 'source/closing':
                text.set('font-family', FONT_MONO)
                text.set('font-size', '23')
                text.set('font-weight', '700')
                text.set('letter-spacing', '2.4')
                text.set('y', '54')
                text.set('dominant-baseline', 'middle')
        if name == 'source/info-0':
            frame = [e for e in root if e.tag.endswith('path')][1]
            frame.set('stroke', accent); frame.set('stroke-width', '2.5')
            frame.set('fill', '#211c18' if theme == 'dark' else '#fff4e9')
        raw = ''.join(ET.tostring(e, encoding='unicode') for e in root)
    if strip_hack_routes:
        # Reuse artwork only: the new parent owns the complete network.
        raw = raw[raw.index("<defs>"):]
    raw = project_cover(raw, name, theme)
    ident = name.split("/")[-1] + str(x)
    for old, new in [("float", f"float-{ident}"), ("shadow", f"shadow-{ident}")]:
        raw = raw.replace(f'id="{old}"', f'id="{new}"')
        raw = raw.replace(f'url(#{old})', f'url(#{new})')
    return (
        f'<svg x="{x}" y="{y}" width="{width}" height="{height}" '
        f'viewBox="{view_box}">{raw}</svg>'
    )


def compose(group: str, theme: str) -> str:
    wire, orange = THEMES[theme]
    art = SRC[group]

    if group == "main":
        height = 465
        body = (
            route("M372 10V30M124 30H620M124 30V52M372 30V52M620 30V52", wire)
            + route("M124 311V341M372 311V373M620 311V341M124 341H620M372 430V452", wire)
            + node(372, 10, orange) + node(372, 452, orange)
        )
        for i in range(3):
            body += embed(art[i], theme, i * 248, 45, 248, 278, "0 0 624 700")
        body += embed(art[3], theme, 248, 366, 248, 76.308, "0 0 624 192")

    elif group == "gallery":
        height = 591
        body = (
            font_styles()
            + route("M372 10V30M124 30H620M124 30V48M372 30V48M620 30V48", wire)
            + route("M124 225V288M372 225V288M620 225V288M124 262H620", wire)
            + route("M124 345V377H620V345M372 345V377M248 377V403M496 377V403", wire)
            + route("M248 460V492H496V460M372 492V519", wire)
            + node(372, 10, orange)
        )
        for i in range(3):
            body += embed(art[i], theme, i * 248, 42, 248, 195.54, "0 0 624 492")
        for i in range(3):
            body += embed(art[3 + i], theme, i * 248, 281, 248, 76.308, "0 0 624 192")
        for i in range(2):
            body += embed(art[6 + i], theme, 124 + i * 248, 396, 248, 76.308, "0 0 624 192")
        body += embed(art[8], theme, 248, 512, 248, 76.308, "0 0 624 192")

    else:
        height = 385
        body = (
            font_styles()
            + route("M372 7V23M186 23H558M186 23V63M558 23V63", wire)
            + route("M186 282V305M558 282V305M186 305H558M372 305V335", wire)
            + node(372, 7, orange) + node(372, 305, orange)
        )
        body += embed(art[0], theme, 0, 20, 372, 294, "0 0 744 588", True)
        body += embed(art[1], theme, 372, 20, 372, 294, "0 0 744 588", True)
        body += embed(art[2], theme, 248, 327, 248, 48.487, "0 0 624 122")

    body += connection_details(group, theme)
    result = (
        f'<svg xmlns="{XML_NS}" width="1488" height="{height * 2}" '
        f'viewBox="0 0 744 {height}" role="img" '
        f'aria-label="{group.title()} software project illustration">'
        f'<title>{group.title()} projects</title>{body}</svg>'
    )
    ET.fromstring(result)  # catches invalid XML entities before committing
    return result


def main() -> None:
    for theme in THEMES:
        for group in SRC:
            target = DEST / f"composed-{group}-{theme}.svg"
            target.write_text(compose(group, theme), encoding="utf-8")
            print("Wrote", target.relative_to(ROOT))


if __name__ == "__main__":
    main()
