import re
from urllib.parse import urlparse
import ipaddress

def has_ip(url):

    try:
        host = urlparse(url).netloc
        ipaddress.ip_address(host)
        return 1

    except:
        return 0


def extract_features(url):

    parsed = urlparse(url)

    domain = parsed.netloc
    path = parsed.path

    url_len = len(url)

    num_digits = sum(
        c.isdigit()
        for c in url
    )

    digit_ratio = num_digits / max(
        url_len,
        1
    )

    subdomain_count = max(
        len(
            domain.split(".")
        ) - 2,
        0
    )

    has_https = 1 if (
        parsed.scheme == "https"
    ) else 0

    special_chars = len(
        re.findall(
            r'[@?=&%_-]',
            url
        )
    )

    has_at = 1 if '@' in url else 0

    hyphen_count = url.count('-')

    folder_count = path.count('/')

    suspicious_tld = 1 if domain.endswith(
        (
            ".tk",
            ".ml",
            ".ga",
            ".cf",
            ".gq"
        )
    ) else 0

    ip_flag = has_ip(url)

    return [

        url_len,

        num_digits,

        digit_ratio,

        subdomain_count,

        has_https,

        special_chars,

        has_at,

        hyphen_count,

        folder_count,

        suspicious_tld,

        ip_flag

    ]