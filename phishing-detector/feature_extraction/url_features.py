# # phishing-detector/feature_extraction/url_features.py

# import re
# from urllib.parse import urlparse

# def extract_url_features(url):
#     parsed = urlparse(url)
#     features = {
#         "url_length": len(url),
#         "hostname_length": len(parsed.netloc),
#         "path_length": len(parsed.path),
#         "has_ip": bool(re.search(r'\d+\.\d+\.\d+\.\d+', url)),
#         "has_at": '@' in url,
#         "has_redirect": '//' in parsed.path,
#         "has_https": 'https' in parsed.scheme,
#         "count_dots": url.count('.'),
#         "count_hyphens": url.count('-'),
#         "count_slashes": url.count('/'),
#         "count_www": url.count('www'),
#         "count_digits": sum(c.isdigit() for c in url),
#         "count_letters": sum(c.isalpha() for c in url),
#         "uses_https": int(parsed.scheme == 'https'),
#     }
#     return features







import re
from urllib.parse import urlparse

def extract_url_features(url: str) -> dict:
    parsed = urlparse(url)
    return {
        "url_length": len(url),
        "hostname_length": len(parsed.netloc),
        "has_ip": bool(re.search(r'\d+\.\d+\.\d+\.\d+', url)),
        "has_at": '@' in url,
        "count_dots": url.count('.'),
        "count_hyphens": url.count('-'),
        "count_slashes": url.count('/'),
        "uses_https": int(parsed.scheme == 'https'),
    }

    return features


