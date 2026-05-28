from urllib.parse import urlparse

def extract_ssl_features(url):
    parsed = urlparse(url)
    return {
        "ssl_valid": 1 if parsed.scheme == 'https' else 0
    }


### feature_extraction/whois_features.py

def extract_whois_features(url):
    return {
        "domain_age": 5  # Placeholder for WHOIS age feature
    }
