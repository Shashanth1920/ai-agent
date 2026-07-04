import trafilatura


def extract_webpage(url: str) -> str:
    """
    Download a webpage and extract its main textual content.
    """

    downloaded = trafilatura.fetch_url(url)

    if downloaded is None:
        return ""

    extracted = trafilatura.extract(downloaded)

    return extracted or ""