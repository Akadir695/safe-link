from ipaddress import ip_address
from urllib.parse import urlparse

MAX_URL_LENGTH = 200


def uses_ip_address(url):
    host = urlparse(url).hostname
    try:
        ip_address(host)
        return True
    except ValueError:
        return False


def has_at_trick(url):
    return "@" in urlparse(url).netloc


def is_very_long(url):
    return len(url) > MAX_URL_LENGTH


def find_warnings(url):
    warnings = []
    if uses_ip_address(url):
        warnings.append("Uses an IP address instead of a website name")
    if has_at_trick(url):
        warnings.append("Uses an @ sign to hide the real website")
    if is_very_long(url):
        warnings.append("Is unusually long")
    return warnings
