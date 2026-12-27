import json
import unittest
from tools import growth as g


class Growth(unittest.TestCase):
    def test_exact_views(self):
        for path, expected in zip(['agent-discovery.json','docs/growth/index.html'],g.build(g.read_inputs())):
            self.assertEqual((g.ROOT / path).read_bytes(), expected.encode())

    def test_external_reading_links_are_for_readers_only(self):
        raw, page = g.build(g.read_inputs())
        guide = (g.ROOT / 'docs/JOIN_RESEARCH.md').read_text(encoding='utf-8')
        self.assertNotIn('appliedfrontier.nl', raw)
        for url in ('https://appliedfrontier.nl/en/', 'https://appliedfrontier.nl/en/search/'):
            self.assertIn(f'href="{url}"', page)
            self.assertIn(f']({url})', guide)

    def test_claims(self):
        for key,value in [('status','held'),('stage','lab')]:
            data=g.read_inputs()
            data['experiments']['experiments'][0][key]=value
            with self.assertRaises(ValueError):
                g.build(data)

    def test_duplicate(self):
        data=g.read_inputs()
        rows=data['experiments']['experiments']
        rows.append(rows[0])
        with self.assertRaises(ValueError):
            g.build(data)

    def test_no_promotion(self):
        data=g.read_inputs()
        data['experiments']['physical_ftl_demonstrated']=True
        with self.assertRaises(ValueError):
            g.build(data)

    def test_isolation(self):
        raw, page=g.build(g.read_inputs())
        record=json.loads(raw)
        self.assertFalse(any(record[k] for k in ('execution','managed_onboarding','campaign')))
        self.assertIsNone(record['metrics']['independent_replications'])
        self.assertIn('availability may have changed',page)
        self.assertNotIn('<script',page.lower())
        for value in record.values():
            if str(value).startswith('https:'):
                self.assertTrue(value == g.URL or value.startswith((g.URL+'/', 'https://raw.githubusercontent.com/'+g.REPO+'/')))

    def test_untrusted_payload(self):
        data=g.read_inputs()
        data['experiments']['experiments'][0]['method']='<script>unsafe()</script>'
        self.assertEqual(g.build(data),g.build(g.read_inputs()))

    def test_external_index_rejected(self):
        for raw in (b'{"repository":"https://github.com/SEVENSA-NL/another"}',
                    b'{"path":"../private"}', b'{"command":"run"}', b'{}'):
            with self.assertRaises(ValueError):
                g.verify_index(raw)
