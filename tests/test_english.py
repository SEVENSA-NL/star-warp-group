"""Language regression checks. Build test strings from fragments to keep fixtures unambiguous."""
import json
from pathlib import Path
import tempfile
import unittest

from scripts import check_english as language


class WorkingLanguage(unittest.TestCase):
    def problems(self, filename, content):
        with tempfile.TemporaryDirectory() as folder:
            dest = Path(folder) / filename
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(content, encoding='utf-8')
            return list(language.violations(Path(folder)))

    def test_public_tree(self):
        self.assertEqual(list(language.violations()), [])

    def test_new_and_mixed_prose(self):
        specimen = 'D' + 'it is e' + 'en te' + 'kst'
        for name in ['README.md', 'docs/note.md', 'formal/Proof.lean', 'src/f.py',
                     'data/report.csv', '.github/ISSUE_TEMPLATE/question.md', 'new/file.rst']:
            with self.subTest(path=name):
                self.assertTrue(self.problems(name, 'A valid English opening.\n' + specimen))

    def test_warnings_for_short_and_structured_content(self):
        heading = 'Resul' + 'taten'
        self.assertTrue(self.problems('docs/note.md', '# ' + heading.upper()))
        self.assertTrue(self.problems('tasks.json', json.dumps({'tasks': [{'title': heading}]})))
        self.assertTrue(self.problems('data/file.json', '{"title_' + 'nl": "A test"}'))
        self.assertTrue(self.problems('web/page.html', '<html lang="' + 'nl-NL">'))
        self.assertTrue(self.problems('docs/REPORT_' + 'NL.md', 'Short report'))

    def test_directory_and_link_regressions(self):
        for name in ['docs/nl/guide.md', 'docs/onder' + 'zoek.md']:
            self.assertTrue(self.problems(name, 'Short report'))
        self.assertTrue(self.problems('docs/index.md', '[Report](REPORT_' + 'NL.md)'))
        self.assertFalse(self.problems('docs/index.md', '[Original](https://example.org/REPORT_' + 'NL.md)'))

    def test_standard_terms_and_urls(self):
        for line in ['de Sitter spacetime and van der Waals forces', 'All criteria were met.',
                     'er, nu = field(r)', 'Dan met the team and built rapport.', 'Morgen et al.', 'The time taken over two legs is finite.',
                     'https://example.org/' + 'on' + 'derzoek', 'Let κ ≥ 0, c > 0 and ℓ ≥ 1 m.']:
            self.assertEqual(self.problems('test.md', line), [])

    def test_generated_and_temporary_files(self):
        heading = 'Onder' + 'zoek'
        self.assertTrue(self.problems('docs/generated/index.html', heading))
        self.assertFalse(self.problems('formal/.lake/packages/mathlib/file.md', heading))

    def test_discovery_uses_the_current_index(self):
        from tools import growth
        import hashlib
        data = (growth.ROOT / 'data/agent-tasks.json').read_bytes()
        self.assertEqual(hashlib.sha256(data).hexdigest(), growth.INDEX)
        growth.verify_index(data)
        self.assertEqual(json.loads(growth.build(growth.read_inputs())[0])['working_language'], 'en')
