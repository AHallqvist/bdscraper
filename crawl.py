def normalize_url(url):
    from urllib.parse import urlparse
    parsed_url = urlparse(url)
    netloc = parsed_url.netloc
    if parsed_url.port is not None:
        netloc = netloc.rsplit(":", 1)[0]
    path = parsed_url.path.rstrip("/")
    return f"{netloc}{path}"
