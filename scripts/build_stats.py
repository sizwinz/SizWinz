#!/usr/bin/env python3
"""Render cached GitHub data in the profile's chamfered orange/slate theme."""
import base64
import json
from datetime import date, timedelta
from pathlib import Path
from xml.etree import ElementTree as ET
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
FONTS_DIR = ROOT / 'source' / 'fonts'

FONT_DISPLAY = "'Space Grotesk','Segoe UI',Arial,sans-serif"
FONT_SANS = "'Inter','Segoe UI',-apple-system,BlinkMacSystemFont,'DejaVu Sans',Arial,sans-serif"
FONT_MONO = "'JetBrains Mono',ui-monospace,'Cascadia Mono','DejaVu Sans Mono',monospace"

EMBEDDED_FONTS = [
    ('Space Grotesk', 700, 'SpaceGrotesk-700.woff2'),
    ('Inter', 500, 'Inter-500.woff2'),
    ('JetBrains Mono', 500, 'JetBrainsMono-500.woff2'),
    ('JetBrains Mono', 700, 'JetBrainsMono-700.woff2'),
]


def font_styles():
    rules = []
    for family, weight, filename in EMBEDDED_FONTS:
        encoded = base64.b64encode((FONTS_DIR / filename).read_bytes()).decode('ascii')
        rules.append(
            f"@font-face{{font-family:'{family}';font-style:normal;font-weight:{weight};"
            f"src:url('data:font/woff2;base64,{encoded}') format('woff2');}}"
        )
    return '<style>' + ''.join(rules) + '</style>'


def streaks(days, today):
    counts = {date.fromisoformat(d['date']): d['contributionCount'] for d in days}
    longest = run = 0
    previous = None
    for day in sorted(counts):
        if previous is not None and day != previous + timedelta(days=1):
            run = 0
        run = run + 1 if counts[day] > 0 else 0
        longest = max(longest, run)
        previous = day
    end = today if counts.get(today, 0) else today - timedelta(days=1)
    current = 0
    while counts.get(end, 0) > 0:
        current += 1
        end -= timedelta(days=1)
    return current, longest


def render(data, theme):
    dark = theme == 'dark'
    panel, border, ink, muted, orange, inset = (
        ('#191c1e', '#353a3d', '#e8e3d9', '#bfc4c9', '#df6124', '#101213') if dark
        else ('#f3f2ef', '#b9c0c1', '#242b31', '#55616a', '#c34f1b', '#ecece9'))
    parts = [font_styles()]

    def text(x, y, value, size=13, color=None, weight=500, anchor='start', family=FONT_SANS, tracking=0):
        ls = f' letter-spacing="{tracking}"' if tracking else ''
        parts.append(f'<text x="{x}" y="{y}" fill="{color or ink}" '
                     f'font-family="{family}" font-size="{size}" '
                     f'font-weight="{weight}" text-anchor="{anchor}"{ls}>{escape(str(value))}</text>')

    parts.append(f'<path d="M12 12H732V380L712 400H12Z" fill="{panel}" stroke="{border}"/>')
    parts.append(f'<path d="M24 24H720V61H24Z" fill="{inset}"/>')
    text(38, 47, 'GITHUB / SIZWINZ', 11.5, orange, 700, family=FONT_MONO, tracking=1.3)
    text(704, 47, 'BUILD · SHARE · REPEAT', 9.5, muted, 500, anchor='end', family=FONT_MONO, tracking=1.0)
    text(38, 94, 'By the numbers', 20, weight=700, family=FONT_DISPLAY, tracking=-0.3)
    text(398, 94, 'Languages I build with', 18, weight=700, family=FONT_DISPLAY, tracking=-0.2)
    collection = data['contributions']
    calendar = collection['contributionCalendar']
    days = [day for week in calendar['weeks'] for day in week['contributionDays']]
    today = date.fromisoformat(collection['endedAt'][:10])
    current, longest = streaks(days, today)
    rows = [('Project stars', data['project_stars']),
            ('Commits · past year', collection['totalCommitContributions']),
            ('Pull requests · past year', collection['totalPullRequestContributions']),
            ('Issues · past year', collection['totalIssueContributions']),
            ('Repos committed to · past year', collection['totalRepositoriesWithContributedCommits'])]
    for i, (label, value) in enumerate(rows):
        y = 128 + i * 26
        text(38, y, label, 12, muted, family=FONT_SANS)
        text(342, y, f'{value:,}', 14.5, orange if i == 0 else ink, 700, 'end', family=FONT_DISPLAY)
    languages = data['languages']
    total = sum(item['bytes'] for item in languages)
    top = languages[:6]
    x = 398
    for i, item in enumerate(top):
        percentage = item['bytes'] / total if total else 0
        color = item['color'] or orange
        parts.append(f'<rect x="{x}" y="111" width="{percentage * 306}" height="8" fill="{color}"/>')
        x += percentage * 306
        col, row = i % 2, i // 2
        lx, ly = 398 + col * 160, 143 + row * 27
        parts.append(f'<rect x="{lx}" y="{ly - 8}" width="6" height="6" fill="{color}"/>')
        text(lx + 12, ly, item['name'], 11.5, muted, family=FONT_SANS)
        text(lx + 146, ly, f'{percentage * 100:.1f}%', 11, ink, 500, anchor='end', family=FONT_MONO)
    if x < 704:
        parts.append(f'<rect x="{x}" y="111" width="{704 - x}" height="8" fill="{border}"/>')
    text(398, 236, 'Public owned repos · non-forks · code bytes', 10, muted, family=FONT_SANS)
    parts.append(f'<path d="M38 262H706M372 110V243" stroke="{border}" fill="none"/>')
    for x, value, label in [(145, calendar['totalContributions'], 'CONTRIBUTIONS'),
                            (372, current, 'CURRENT STREAK'), (599, longest, 'LONGEST STREAK')]:
        text(x, 312, f'{value:,}', 33, orange if x == 372 else ink, 700, 'middle', family=FONT_DISPLAY, tracking=-0.8)
        text(x, 338, label, 9.5, muted, 700, 'middle', family=FONT_MONO, tracking=1.3)
    text(372, 364, 'Contribution calendar · past year · streaks in days', 10, muted, anchor='middle', family=FONT_SANS)
    text(38, 386, 'Stars: public owned + featured org repos', 9.5, muted, family=FONT_SANS)
    text(704, 386, 'Updated ' + data['updated_at'][:10] + ' UTC', 9, muted, 500, anchor='end', family=FONT_MONO)
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" width="1488" height="824" '
           'viewBox="0 0 744 412" role="img" aria-label="SizWinz GitHub statistics">'
           '<title>SizWinz GitHub statistics</title>' + ''.join(parts) + '</svg>')
    ET.fromstring(svg)
    return svg


def main():
    data = json.loads((ROOT / 'assets/github-metrics.json').read_text(encoding='utf-8'))
    for theme in ('dark', 'light'):
        (ROOT / 'assets' / f'github-stats-{theme}.svg').write_text(render(data, theme), encoding='utf-8')


if __name__ == '__main__':
    main()
