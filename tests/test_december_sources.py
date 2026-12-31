"""Offline checks for the five works reviewed on 31 December 2026."""
import json
from pathlib import Path
import unittest


REGISTER = Path(__file__).resolve().parents[1] / 'data' / 'sources.json'
JOURNAL_DOI = '10.1007/s00006-026-01474-2'


class DecemberSources(unittest.TestCase):
    def setUp(self):
        self.register = json.loads(REGISTER.read_text(encoding='utf-8'))
        self.rows = self.register['sources']

    def test_register_totals_and_identity(self):
        summary = self.register['summary']
        self.assertEqual(summary['records'], len(self.rows))
        self.assertEqual(summary['unique_urls'], len({row['url'] for row in self.rows}))
        self.assertEqual(len(self.rows), len({row['id'] for row in self.rows}))
        self.assertGreaterEqual(self.register['as_of'], '2026-12-31')
        # A journal article and its arXiv deposit describe one work.
        for key in ('2612.49144', '2612.48355', '2612.49066', '2612.48727', '2612.48420', JOURNAL_DOI):
            with self.subTest(key=key):
                matches = [row for row in self.rows if any(
                    key in value for value in (row['url'], row.get('doi', ''), *row.get('aliases', []))
                )]
                self.assertEqual(len(matches), 1)

    def test_versions_and_reading_scope(self):
        linked = {row['url']: row for row in self.rows}
        for number in ('49144', '48355', '49066', '48727', '48420'):
            with self.subTest(number=number):
                version = f'2612.{number}v1'
                row = linked['https://arxiv.org/abs/' + version]
                self.assertEqual(row['version'], 'arXiv:' + version)
                self.assertEqual(row['arxiv_submitted'], '2026-12-30')
                self.assertEqual(row['discovered_date'], '2026-12-31')
                self.assertEqual(row['accessed_date'], '2026-12-31')
                self.assertIn('https://arxiv.org/pdf/' + version, row['aliases'])
                if number == '48727':
                    self.assertEqual(row['publication_status'], 'peer_reviewed')
                    self.assertEqual(row['doi'], JOURNAL_DOI)
                    self.assertEqual(row['published_online'], '2026-11-11')
                    self.assertEqual(row['year'], 2027)
                else:
                    self.assertEqual(row['publication_status'], 'preprint')
                    self.assertEqual(row['doi'], '10.48550/arXiv.2612.' + number)
                for field in ('locator', 'reading_depth', 'claim_summary', 'limitation', 'proposed_control'):
                    self.assertTrue(row[field].strip(), field)
                self.assertEqual(row['full_text_redistribution'], 'link_only_unless_license_verified')
