#!/usr/bin/env python3
"""Native SVG footer buttons and stack panel, matching the profile cards."""
import base64
from pathlib import Path
from xml.sax.saxutils import escape
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
STACK = [
    ('Languages', ['Python', 'TypeScript', 'C#', 'Go', 'Dart', 'JavaScript', 'HTML5', 'CSS3', 'SQL', 'Bash']),
    ('Frameworks & UI', ['React', 'Next.js', 'Vite', 'FastAPI', 'Flutter', '.NET 8', 'Streamlit', 'Tailwind CSS', 'WPF', 'Tauri']),
    ('AI / ML', ['Claude', 'Codex', 'Gemini', 'Hugging Face', 'PyTorch', 'Transformers', 'LangChain', 'OCR']),
    ('Databases', ['MongoDB', 'PostgreSQL', 'Redis', 'Supabase', 'SQLite']),
    ('Tools & platforms', ['Docker', 'Git', 'GitHub', 'Linux', 'VS Code', 'Vercel', 'GitHub Pages', 'Figma', 'Termux']),
    ('Utilities', ['ngrok', 'playit.gg', 'FFmpeg', 'yt-dlp', 'Tampermonkey', 'Minecraft server tools']),
]


def palette(theme):
    return (('#191c1e', '#353a3d', '#e8e3d9', '#bfc4c9', '#df6124', '#101213')
            if theme == 'dark' else
            ('#f3f2ef', '#b9c0c1', '#242b31', '#55616a', '#c34f1b', '#ecece9'))


def text(x, y, value, size=13, color='#e8e3d9', weight=500, anchor='start'):
    return (f'<text x="{x}" y="{y}" fill="{color}" font-family="DejaVu Sans,Arial,sans-serif" '
            f'font-size="{size}" font-weight="{weight}" text-anchor="{anchor}">{escape(str(value))}</text>')


def document(body, width, height, title):
    attribute_title = escape(title, {'"': '&quot;'})
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{width * 2}" height="{height * 2}" '
           f'viewBox="0 0 {width} {height}" role="img" aria-label="{attribute_title}">'
           f'<title>{escape(title)}</title>{body}</svg>')
    ET.fromstring(svg)
    return svg


def stack_panel(theme):
    panel, border, ink, muted, accent, inset = palette(theme)
    body = f'<path d="M12 12H732V546L712 566H12Z" fill="{panel}" stroke="{border}"/>'
    body += text(32, 44, 'TECH STACK / EVER USED', 15, accent, 700)
    body += f'<path d="M32 62H712" stroke="{border}"/>'
    for index, (label, items) in enumerate(STACK):
        left = 32 + (index % 2) * 348
        top = 82 + (index // 2) * 160
        body += f'<rect x="{left}" y="{top}" width="332" height="148" rx="3" fill="{inset}" stroke="{border}"/>'
        body += f'<path d="M{left + 16} {top + 18}V{top + 30}" stroke="{accent}" stroke-width="2"/>'
        body += text(left + 26, top + 28, label, 13, ink, 700)
        x, cy = left + 16, top + 44
        for item in items:
            # A fixed-width font makes chip sizing deterministic on every runner.
            width = len(item) * 7.2 + 20
            if x + width > left + 316:
                x, cy = left + 16, cy + 33
            body += f'<rect x="{x}" y="{cy}" width="{width}" height="26" rx="2" fill="{panel}" stroke="{border}"/>'
            body += (f'<text x="{x + 10}" y="{cy + 17}" fill="{muted}" '
                     f'font-family="DejaVu Sans Mono,monospace" font-size="12">{escape(item)}</text>')
            x += width + 8
    return document(body, 744, 578, 'Tech Stack Ever Used: ' + '; '.join(label + ': ' + ', '.join(items) for label, items in STACK))


def footer_button(slug, label, theme):
    panel, border, ink, muted, accent, inset = palette(theme)
    body = f'<path d="M6 6H170V39L159 50H6Z" fill="{panel}" stroke="{border}"/>'
    if slug == 'pocketmc':
        logo = base64.b64encode((ROOT / 'assets/project-logos/web/pocketmc.png').read_bytes()).decode()
        body += f'<image x="18" y="15" width="26" height="26" href="data:image/png;base64,{logo}"/>'
    elif slug == 'website':
        body += (f'<g fill="none" stroke="{accent}" stroke-width="1.5">'
                 '<circle cx="31" cy="28" r="11"/><ellipse cx="31" cy="28" rx="5" ry="11"/>'
                 '<path d="M20 28H42M23 22H39M23 34H39"/></g>')
    else:
        logo = ET.parse(ROOT / 'source/dslabs.svg').getroot()
        paths = ''.join(f'<path d="{path.attrib["d"]}"/>' for path in logo)
        body += (f'<svg x="18" y="15" width="26" height="26" viewBox="{logo.attrib["viewBox"]}" '
                 f'data-role="dslabs-logo"><g fill="{accent}">{paths}</g></svg>')
    body += text(54, 33, label, 12, ink, 600)
    return document(body, 176, 56, label)


def setup_panel(theme):
    panel, border, ink, muted, accent, inset = palette(theme)
    original = ET.parse(ROOT / 'source/setup-original.svg').getroot()
    # The supplied SVG is traced line art: its white paths are the devices,
    # while the black group is an export background. Retain device geometry
    # and omit the exporter's editor transforms and interactive styling.
    artwork = next(group for group in original
                   if group.get('fill') == 'rgb(255,255,255)')
    paths = ''.join(ET.tostring(ET.Element('path', {'d': path.get('d', '')}), encoding='unicode')
                    for path in artwork.iter('{http://www.w3.org/2000/svg}path'))
    body = f'<path d="M12 12H732V240L712 260H12Z" fill="{panel}" stroke="{border}"/>'
    body += text(32, 44, 'MY SETUP', 15, accent, 700)
    body += f'<path d="M32 62H712" stroke="{border}"/>'
    body += f'<rect x="32" y="76" width="680" height="170" rx="3" fill="{inset}"/>'
    body += (f'<svg x="32" y="76" width="680" height="170" viewBox="0 0 25080 6270">'
             f'<g fill="{ink}" stroke="{ink}" stroke-width="8">{paths}</g></svg>')
    return document(body, 744, 272, 'My setup: laptop, phone, mouse and earbuds')


def coffee_icon(theme):
    _, _, ink, _, accent, _ = palette(theme)
    body = (f'<g fill="none" stroke="{ink}" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
            '<path d="M11 14H31L29 37H13Z"/><path d="M9 10H33V14H9Z"/>'
            '<path d="M14 6H28M17 20H26M15 32H28"/></g>'
            f'<path d="M21 30L16 25C12 21 18 18 21 22C24 18 30 21 26 25Z" fill="{accent}"/>')
    return document(body, 44, 44, 'Buy Me a Coffee')


def main():
    for theme in ('dark', 'light'):
        (ROOT / f'assets/setup-{theme}.svg').write_text(setup_panel(theme), encoding='utf-8')
        (ROOT / f'assets/tech-stack-grid-{theme}.svg').write_text(stack_panel(theme), encoding='utf-8')
        (ROOT / f'assets/social-coffee-{theme}.svg').write_text(coffee_icon(theme), encoding='utf-8')
        for slug, label in [('website', 'sahaj33.me'), ('pocketmc', 'PocketMC'), ('dslabs', 'DS Labs')]:
            (ROOT / f'assets/link-{slug}-{theme}.svg').write_text(footer_button(slug, label, theme), encoding='utf-8')


if __name__ == '__main__':
    main()
