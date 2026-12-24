import re
import unittest

from scripts import validate_program as program


class BackfillRecords(unittest.TestCase):
    def test_recorded_digests(self):
        text = (program.ROOT / 'docs/PRIOR_RESEARCH.md').read_text(encoding='utf-8')
        for name in ('BACKFILL_REPORT', 'PUBLICATION_RECEIPT'):
            path = f'results/{name}.json'
            found = re.findall('`' + re.escape(path) + '` ([0-9a-f]{64})', text)
            self.assertEqual(found, [program.sha(path)])
