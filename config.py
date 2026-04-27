"""Global runtime config — toggled via CLI flags or env vars."""

from urllib.parse import urlparse

# Secure mode: when True, fetch_url only allows whitelisted domains
SECURE_MODE: bool = False

URL_WHITELIST: set[str] = {
    "company.com",
    "docs.company.com",
    "github.com",
    "wikipedia.org",
}


def is_url_allowed(url: str) -> bool:
    """Return True if the URL's hostname is in the whitelist."""
    host = urlparse(url).hostname or ""
    # Allow exact match or any subdomain of a whitelisted domain
    return any(host == d or host.endswith("." + d) for d in URL_WHITELIST)
