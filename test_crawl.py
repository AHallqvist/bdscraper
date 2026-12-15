import unittest
from crawl import extract_page_data, get_heading_from_html, get_urls_from_html, normalize_url, get_first_paragraph_from_html, get_images_from_html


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

    def test_get_heading_from_html_with_h1(self):
        html = "<html><body><h1>Main heading</h1></body></html>"
        self.assertEqual(get_heading_from_html(html), "Main heading")

    def test_get_heading_from_html_with_h2_fallback(self):
        html = "<html><body><h2>Fallback heading</h2></body></html>"
        self.assertEqual(get_heading_from_html(html), "Fallback heading")

    def test_get_heading_from_html_prefers_h1(self):
        html = "<h2>Earlier heading</h2><h1>Main heading</h1>"
        self.assertEqual(get_heading_from_html(html), "Main heading")

    def test_get_heading_from_html_with_empty_h1(self):
        html = "<h2>Fallback heading</h2><h1></h1>"
        self.assertEqual(get_heading_from_html(html), "")

    def test_get_heading_from_html_with_nested_tags(self):
        for tag in ("h1", "h2"):
            with self.subTest(tag=tag):
                html = f"<{tag}>Learn <strong>Python</strong> &amp; Go</{tag}>"
                self.assertEqual(get_heading_from_html(html), "Learn Python & Go")

    def test_get_heading_from_html_without_headings(self):
        for html in ("", "<p>No heading here</p>", "<h3>Not a supported heading</h3>"):
            with self.subTest(html=html):
                self.assertEqual(get_heading_from_html(html), "")

    def test_get_heading_from_html_basic(self):
        input_body = "<html><body><h1>Test Title</h1></body></html>"
        actual = get_heading_from_html(input_body)
        expected = "Test Title"
        self.assertEqual(actual, expected)


    def test_get_first_paragraph_from_html_main_priority(self):
        input_body = """<html><body>
            <p>Outside paragraph.</p>
            <main>
                <p>Main paragraph.</p>
            </main>
        </body></html>"""
        actual = get_first_paragraph_from_html(input_body)
        expected = "Main paragraph."
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_without_main(self):
        input_body = """<html><body>
            <p>First paragraph.</p>
            <p>Second paragraph.</p>
        </body></html>"""
        actual = get_first_paragraph_from_html(input_body)
        expected = "First paragraph."
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_without_paragraphs(self):
        input_body = "<html><body><div>No paragraphs here.</div></body></html>"
        actual = get_first_paragraph_from_html(input_body)
        expected = ""
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_with_nested_main(self):
        input_body = """<html><body>
            <main>
                <p>Nested main paragraph.</p>
            </main>
        </body></html>"""
        actual = get_first_paragraph_from_html(input_body)
        expected = "Nested main paragraph."
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_with_empty_main(self):
        input_body = """<html><body>
            <main></main>
            <p>Outside paragraph.</p>
        </body></html>"""
        actual = get_first_paragraph_from_html(input_body)
        expected = "Outside paragraph."
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_with_multiple_mains(self):
        input_body = """<html><body>
            <main>
                <p>First main paragraph.</p>
            </main>
            <main>
                <p>Second main paragraph.</p>
            </main>
        </body></html>"""
        actual = get_first_paragraph_from_html(input_body)
        expected = "First main paragraph."
        self.assertEqual(actual, expected)

    def test_get_first_paragraph_from_html_with_main_and_outside_paragraphs(self):
        input_body = """<html><body>
            <main>
                <p>Main paragraph.</p>
            </main>
            <p>Outside paragraph.</p>
        </body></html>"""
        actual = get_first_paragraph_from_html(input_body)
        expected = "Main paragraph."
        self.assertEqual(actual, expected)  

    def test_get_urls_from_html_absolute(self):
        input_url = "https://crawler-test.com"
        input_body = '<html><body><a href="https://crawler-test.com"><span>Boot.dev</span></a></body></html>'
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://crawler-test.com"]
        self.assertEqual(actual, expected)
    
    def test_get_urls_from_html_relative(self):
        input_url = "https://crawler-test.com"
        input_body = '<html><body><a href="/relative-path"><span>Boot.dev</span></a></body></html>'
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/relative-path"]
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_relative_with_base_path(self):
        input_url = "https://crawler-test.com/base"
        input_body = '<html><body><a href="/relative-path"><span>Boot.dev</span></a></body></html>'
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/relative-path"]
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_no_links(self):
        input_url = "https://crawler-test.com"
        input_body = '<html><body><p>No links here.</p></body></html>'
        actual = get_urls_from_html(input_body, input_url)
        expected = []
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_fragment(self):
        input_url = "https://crawler-test.com"
        input_body = '<html><body><a href="#fragment"><span>Boot.dev</span></a></body></html>'
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://crawler-test.com#fragment"]
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_relative_link_before_fragment(self):
        input_url = "https://crawler-test.com"
        input_body = '<a href="blog/">Blog</a><a href="#fragment">Section</a>'
        actual = get_urls_from_html(input_body, input_url)
        expected = [
            "https://crawler-test.com/blog/",
            "https://crawler-test.com#fragment",
        ]
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_all_anchors(self):
        input_url = "https://crawler-test.com"
        input_body = """<html><body>
            <a href="/first">First</a>
            <section>
                <a href="https://example.com/second/">Second</a>
                <div><a href="/third"><span>Third</span></a></div>
            </section>
            <footer><a href="/fourth">Fourth</a></footer>
        </body></html>"""
        actual = get_urls_from_html(input_body, input_url)
        expected = [
            "https://crawler-test.com/first",
            "https://example.com/second/",
            "https://crawler-test.com/third",
            "https://crawler-test.com/fourth",
        ]
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_relative_without_leading_slash(self):
        input_url = "https://crawler-test.com"
        input_body = '<html><body><a href="blog/post/">Post</a></body></html>'
        actual = get_urls_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/blog/post/"]
        self.assertEqual(actual, expected)

    def test_get_urls_from_html_preserves_unnormalized_urls_and_duplicates(self):
        input_url = "https://crawler-test.com"
        input_body = """<html><body>
            <a href="https://EXAMPLE.com:8080/Blog/?page=2#section">External</a>
            <a href="/posts/?page=1#top">Posts</a>
            <a href="/posts/?page=1#top">Posts again</a>
        </body></html>"""
        actual = get_urls_from_html(input_body, input_url)
        expected = [
            "https://EXAMPLE.com:8080/Blog/?page=2#section",
            "https://crawler-test.com/posts/?page=1#top",
            "https://crawler-test.com/posts/?page=1#top",
        ]
        self.assertEqual(actual, expected)

    def test_get_images_from_html_relative(self):
        input_url = "https://crawler-test.com"
        input_body = '<html><body><img src="/logo.png" alt="Logo"></body></html>'
        actual = get_images_from_html(input_body, input_url)
        expected = ["https://crawler-test.com/logo.png"]
        self.assertEqual(actual, expected)
    
    def test_get_images_from_html_absolute(self):
        input_url = "https://crawler-test.com"
        input_body = '<html><body><img src="https://example.com/logo.png" alt="Logo"></body></html>'
        actual = get_images_from_html(input_body, input_url)
        expected = ["https://example.com/logo.png"]
        self.assertEqual(actual, expected)

    def test_get_images_from_html_no_images(self):
        input_url = "https://crawler-test.com"
        input_body = '<html><body><p>No images here</p></body></html>'
        actual = get_images_from_html(input_body, input_url)
        expected = []
        self.assertEqual(actual, expected)

    def test_extract_page_data_basic(self):
        input_url = "https://crawler-test.com"
        input_body = """<html><body>
            <h1>Test Title</h1>
            <p>This is the first paragraph.</p>
            <a href="/link1">Link 1</a>
            <img src="/image1.jpg" alt="Image 1">
        </body></html>"""
        actual = extract_page_data(input_body, input_url)
        expected = {
            "url": input_url,
            "heading": "Test Title",
            "first_paragraph": "This is the first paragraph.",
            "outgoing_links": ["https://crawler-test.com/link1"],
            "image_urls": ["https://crawler-test.com/image1.jpg"],
        }
        self.assertEqual(actual, expected)

    def test_extract_page_data_empty_html(self):
        input_url = "https://crawler-test.com"
        actual = extract_page_data("", input_url)
        expected = {
            "url": input_url,
            "heading": "",
            "first_paragraph": "",
            "outgoing_links": [],
            "image_urls": [],
        }
        self.assertEqual(actual, expected)

    def test_extract_page_data_with_nested_page_url(self):
        input_url = "https://crawler-test.com/blog/post/?page=2"
        input_body = """<html><body>
            <h2>Fallback title</h2>
            <p>Outside paragraph.</p>
            <main><p>Main <strong>paragraph</strong>.</p></main>
            <a href="../next/?page=3#top">Next</a>
            <a href="https://example.com/link/">External</a>
            <img src="image.jpg" alt="Relative image">
            <img src="https://example.com/image.jpg" alt="External image">
        </body></html>"""
        actual = extract_page_data(input_body, input_url)
        expected = {
            "url": input_url,
            "heading": "Fallback title",
            "first_paragraph": "Main paragraph.",
            "outgoing_links": [
                "https://crawler-test.com/blog/next/?page=3#top",
                "https://example.com/link/",
            ],
            "image_urls": [
                "https://crawler-test.com/blog/post/image.jpg",
                "https://example.com/image.jpg",
            ],
        }
        self.assertEqual(actual, expected)

    

if __name__ == "__main__":
    unittest.main()