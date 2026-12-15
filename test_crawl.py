import unittest
from crawl import normalize_url


class TestCrawl(unittest.TestCase):
    def test_normalize_url(self):
        input_url = "https://www.boot.dev/blog/path"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_with_http(self):
        input_url = "http://www.boot.dev/blog/path"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_with_trailing_slash(self):
        input_url = "https://www.boot.dev/blog/path/"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_with_http_and_trailing_slash(self):
        input_url = "http://www.boot.dev/blog/path/"
        actual = normalize_url(input_url)
        expected = "www.boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_without_www(self):
        input_url = "https://boot.dev/blog/path"
        actual = normalize_url(input_url)
        expected = "boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_without_www_and_trailing_slash(self):
        input_url = "https://boot.dev/blog/path/"
        actual = normalize_url(input_url)
        expected = "boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_without_www_and_http(self):
        input_url = "http://boot.dev/blog/path"
        actual = normalize_url(input_url)
        expected = "boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_without_www_and_http_and_trailing_slash(self):
        input_url = "http://boot.dev/blog/path/"
        actual = normalize_url(input_url)
        expected = "boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_with_only_domain(self):
        input_url = "https://www.boot.dev"
        actual = normalize_url(input_url)
        expected = "www.boot.dev"
        self.assertEqual(actual, expected)

    def test_normalize_url_with_only_domain_and_trailing_slash(self):
        input_url = "https://www.boot.dev/"
        actual = normalize_url(input_url)
        expected = "www.boot.dev"
        self.assertEqual(actual, expected)

    def test_normalize_url_with_only_domain_and_http(self):
        input_url = "http://www.boot.dev"
        actual = normalize_url(input_url)
        expected = "www.boot.dev"
        self.assertEqual(actual, expected)

    def test_normalize_url_with_only_domain_and_http_and_trailing_slash(self):
        input_url = "http://www.boot.dev/"
        actual = normalize_url(input_url)
        expected = "www.boot.dev"
        self.assertEqual(actual, expected)

    def test_normalize_url_with_only_domain_without_www(self):
        input_url = "https://boot.dev"
        actual = normalize_url(input_url)
        expected = "boot.dev"
        self.assertEqual(actual, expected)

    def test_normalize_url_with_only_domain_without_www_and_trailing_slash(self):
        input_url = "https://boot.dev/"
        actual = normalize_url(input_url)
        expected = "boot.dev"
        self.assertEqual(actual, expected)

    def test_normalize_url_with_only_domain_without_www_and_http(self):
        input_url = "http://boot.dev"
        actual = normalize_url(input_url)
        expected = "boot.dev"
        self.assertEqual(actual, expected)

    def test_normalize_url_with_only_domain_without_www_and_http_and_trailing_slash(self):
        input_url = "http://boot.dev/"
        actual = normalize_url(input_url)
        expected = "boot.dev"
        self.assertEqual(actual, expected)

    def test_normalize_url_without_www_and_http_and_trailing_slash_and_query(self):
        input_url = "http://boot.dev/blog/path/?query=1"
        actual = normalize_url(input_url)
        expected = "boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_without_www_and_http_and_trailing_slash_and_query_and_fragment(self):
        input_url = "http://boot.dev/blog/path/?query=1#fragment"
        actual = normalize_url(input_url)
        expected = "boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_with_explicit_port(self):
        input_url = "http://boot.dev:8080/blog/path/"
        actual = normalize_url(input_url)
        expected = "boot.dev/blog/path"
        self.assertEqual(actual, expected)

    def test_normalize_url_port_edge_cases(self):
        cases = [
            ("https://boot.dev:443/", "boot.dev"),
            ("http://localhost:0/path/", "localhost/path"),
            ("http://[::1]:8080/path/", "[::1]/path"),
            ("http://[::1]/path/", "[::1]/path"),
            ("http://user:password@boot.dev:8080/path/", "user:password@boot.dev/path"),
        ]
        for input_url, expected in cases:
            with self.subTest(url=input_url):
                self.assertEqual(normalize_url(input_url), expected)

    def test_normalize_url_with_https_and_www_and_trailing_slash(self):
        input_url = "https://www.boot.dev/"
        actual = normalize_url(input_url)
        expected = "www.boot.dev"
        self.assertEqual(actual, expected)

if __name__ == "__main__":
    unittest.main()