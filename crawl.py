from bs4 import BeautifulSoup, Tag
from urllib.parse import urljoin, urlparse

def normalize_url(url):
    parsed_url = urlparse(url)
    netloc = parsed_url.netloc
    if parsed_url.port is not None:
        netloc = netloc.rsplit(":", 1)[0]
    path = parsed_url.path.rstrip("/")
    return f"{netloc}{path}"

def get_heading_from_html(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")
    heading = soup.find("h1")
    if heading is None:
        heading = soup.find("h2")
    if heading and isinstance(heading, Tag):
        return heading.get_text().strip()
    return ""

def get_first_paragraph_from_html(html: str) -> str:
    soup = BeautifulSoup(html, "html.parser")
    main = soup.find("main")
    if main:
        paragraph = main.find("p")
        if paragraph and isinstance(paragraph, Tag):
            return paragraph.get_text().strip()
    paragraph = soup.find("p")
    if paragraph and isinstance(paragraph, Tag):
        return paragraph.get_text().strip()
    return ""

def get_urls_from_html(html, base_url):
    soup = BeautifulSoup(html, "html.parser")
    urls = []
    for a_tag in soup.find_all("a", href=True):
        href = a_tag["href"]
        urls.append(urljoin(base_url, href))
    return urls

def get_images_from_html(html, base_url):
    soup = BeautifulSoup(html, "html.parser")
    images = []
    for img_tag in soup.find_all("img", src=True):
        src = img_tag["src"]
        images.append(urljoin(base_url, src))
    return images

def extract_page_data(html: str, page_url: str):
    return {
        "url": page_url,
        "heading": get_heading_from_html(html),
        "first_paragraph": get_first_paragraph_from_html(html),
        "outgoing_links": get_urls_from_html(html, page_url),
        "image_urls": get_images_from_html(html, page_url),
    }