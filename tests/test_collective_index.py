"""Check the contributor index independently of the frozen analytic tests."""
import unittest
from tools import check_collective as c
from scripts import validate_program as v


class ReviewIndexTests(unittest.TestCase):
    def test_public_review_index(self):
        plan = v.load('data/collective-review.json')
        self.assertEqual(plan['output_sha256'], c.SHA)
        self.assertEqual(plan['transcript'], 'https://raw.githubusercontent.com/SEVENSA-NL/star-warp-group/'
                         + 'a3f4f14d8d51ed67e576c176c313681218fdb9ea/' + c.OUTPUT)
        self.assertEqual([(t['id'], t['blocks'], t['issue']) for t in plan['tasks']],
                         [('SHELL-01', [1,50], 4), ('CLEARANCE-01', [51,100], 6), ('CENTER-TIME-01', [], 6)])
        guide = (c.ROOT/'docs/JOIN_RESEARCH.md').read_text(encoding='utf-8')
        for task in plan['tasks']:
            self.assertIn(task['id'], guide)
            self.assertTrue((c.ROOT/'findings'/(task['finding']+'.json')).is_file())
