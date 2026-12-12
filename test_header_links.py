import unittest
from html.parser import HTMLParser
from pathlib import Path


class AnchorCollector(HTMLParser):
    def __init__(self):
        super().__init__()
        self.hrefs = []

    def handle_starttag(self, tag, attrs):
        if tag == "a":
            href = dict(attrs).get("href")
            if href:
                self.hrefs.append(href)


class HeaderLinkTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        parser = AnchorCollector()
        parser.feed((Path(__file__).parent / "index.html").read_text(encoding="utf-8"))
        cls.hrefs = parser.hrefs

    def test_github_link_uses_owner_profile(self):
        self.assertIn("https://github.com/Pulkit12dhingra", self.hrefs)

    def test_portfolio_link_uses_published_portfolio(self):
        self.assertIn("https://pulkit12dhingra.github.io/portfolio/", self.hrefs)


if __name__ == "__main__":
    unittest.main()

[executed on device: Pulkits-MacBook-Air.local (2b766d8f-7b8f-4226-82b2-e8bcf810a664)]