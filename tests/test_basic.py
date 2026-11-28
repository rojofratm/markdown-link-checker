import unittest,tempfile
from pathlib import Path
from link_checker import broken_links
class TestLinks(unittest.TestCase):
    def test_missing(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'a.md'; p.write_text('[a](missing.md) [b](https://example.com)')
            self.assertEqual(broken_links(p),['missing.md'])
