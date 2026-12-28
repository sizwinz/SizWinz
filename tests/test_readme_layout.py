import re
import unittest
from pathlib import Path


class ReadmeLayoutTests(unittest.TestCase):
    def test_profile_details_are_independent_sections(self):
        readme = (Path(__file__).resolve().parents[1] / 'README.md').read_text(encoding='utf-8')
        depth = 0
        sections = []
        for match in re.finditer(r'<details>|</details>|<summary>(.*?)</summary>', readme):
            if match[0] == '<details>':
                depth += 1
            elif match[0] == '</details>':
                depth -= 1
            else:
                self.assertEqual(depth, 1, 'Each profile section should open independently')
                sections.append(match[1])
        self.assertEqual(depth, 0)
        self.assertEqual(sections, ['About me', 'Setup & current activity', 'Tech stack', 'Quotes I live by'])

    def test_requested_project_rows(self):
        import sys
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
        from build_cards import CARDS
        self.assertEqual([c[0] for c in CARDS['main']], ['pocketmc', 'msm', 'folderpainter', 'ds-labs'])
        self.assertEqual([c[0] for c in CARDS['gallery']], ['soundshift', 'studysage', 'serverpulse', 'watchmark', 'pocketmc-linux', 'skyblock', 'skillwise', 'campus', 'repositories'])

    def test_generated_banner_fills_each_new_project_cover(self):
        import base64
        import sys
        from tempfile import TemporaryDirectory
        from unittest.mock import patch
        sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'scripts'))
        import build_composed
        with TemporaryDirectory() as directory:
            dest = Path(directory)
            (dest / 'project-art').mkdir()
            payload = b'generated banner fixture'
            expected = 'data:image/png;base64,' + base64.b64encode(payload).decode()
            for slug, source, bounds in [('folderpainter', 'feature-folderpainter', (32, 35, 560, 548)),
                                          ('soundshift', 'gallery-soundshift', (32, 24, 560, 325))]:
                (dest / 'project-art' / (slug + '.png')).write_bytes(payload)
                raw = '<path d="M0 0"/><text y="636">Project</text>'
                with patch.object(build_composed, 'DEST', dest):
                    result = build_composed.project_cover(raw, source)
                from xml.etree import ElementTree as ET
                root = ET.fromstring('<svg xmlns="http://www.w3.org/2000/svg">' + result + '</svg>')
                images = list(root.iter('{http://www.w3.org/2000/svg}image'))
                self.assertEqual(len(images), 1)
                self.assertEqual(images[0].get('href'), expected)
                self.assertEqual(tuple(float(images[0].get(k)) for k in ('x','y','width','height')), bounds)
                self.assertEqual(images[0].get('preserveAspectRatio'), 'xMidYMid slice')

    def test_github_stats_card_has_no_profile_link(self):
        readme = (Path(__file__).resolve().parents[1] / 'README.md').read_text(encoding='utf-8')
        self.assertNotIn('href="https://github.com/sizwinz" title="GitHub statistics"', readme)
        self.assertIn('srcset="./assets/github-stats-dark.svg"', readme)
        self.assertIn('src="./assets/github-stats-light.svg"', readme)
