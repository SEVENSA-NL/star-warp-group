import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
import check_lean  # noqa: E402


class LeanRegister(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.root = Path(folder.name)
        (self.root/'formal').mkdir()
        for path in [*(ROOT/'formal').glob('*.lean'), ROOT/'formal/lakefile.toml', ROOT/'formal/validation.json']:
            shutil.copy(path, self.root/'formal')
        shutil.copytree(ROOT/'findings', self.root/'findings')

    def problems(self):
        return ' '.join(check_lean.check(self.root)[0])

    def edit(self, change):
        path = self.root/'formal/validation.json'
        register = json.loads(path.read_text())
        change(register['findings'])
        path.write_text(json.dumps(register))

    def test_repository_register(self):
        self.assertEqual(check_lean.check()[0], [])

    def test_new_finding_needs_an_entry(self):
        self.edit(lambda f: f.pop('SWG-F-0029'))
        self.assertIn('SWG-F-0029: missing', self.problems())

    def test_success_needs_existing_theorems(self):
        self.edit(lambda f: f['SWG-F-0029'].update(status='validated', theorems=['Elastic.invented']))
        self.assertIn('no public theorem Elastic.invented', self.problems())
        self.edit(lambda f: f['SWG-F-0001'].update(status='validated'))
        self.assertIn('SWG-F-0001: claim, theorems', self.problems())

    def test_shortcuts_are_rejected_outside_comments(self):
        path = self.root/'formal/Shell.lean'
        text = path.read_text()
        path.write_text(text+'\n/- sorry /- nested -/ sorry -/ -- sorry\n')
        self.assertEqual(self.problems(), '')
        path.write_text(text+'\ntheorem gap : False := by sorry\n')
        self.assertIn('sorry is not allowed', self.problems())
        self.assertIn('axioms of gap are not printed', self.problems())

    def test_compiler_output_is_judged(self):
        good = "'A.x' depends on axioms: [propext,\n Quot.sound]\n'A.y' does not depend on any axioms"
        self.assertEqual(check_lean.judge(0, good, {'A.x', 'A.y'}), [])
        self.assertTrue(check_lean.judge(1, good, {'A.x', 'A.y'}))
        self.assertTrue(check_lean.judge(0, good, {'A.x', 'A.y', 'A.z'}))
        self.assertTrue(check_lean.judge(0, good.replace('propext', 'sorryAx'), {'A.x', 'A.y'}))


if __name__ == '__main__':
    unittest.main()
