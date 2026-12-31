from urllib.parse import urlparse

import requests
from bs4 import BeautifulSoup


def clean_text(url):
    parsed = urlparse(url)

    if parsed.scheme not in ("http", "https") or not parsed.netloc:
        raise ValueError("Please enter a valid HTTP or HTTPS job URL.")

    response = requests.get(
        url,
        timeout=20,
        headers={"User-Agent": "Mozilla/5.0"}
    )
    response.raise_for_status()

    content_type = response.headers.get("Content-Type", "")
    if "html" not in content_type.lower():
        raise ValueError("The supplied URL did not return an HTML webpage.")

    soup = BeautifulSoup(response.text, "html.parser")

    for element in soup([
        "script", "style", "nav", "footer",
        "header", "noscript", "aside"
    ]):
        element.decompose()

    return " ".join(soup.get_text(" ", strip=True).split())
