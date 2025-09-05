import hashlib
import requests

def pwned_check(password: str) -> bool:
    sha1 = hashlib.sha1(password.encode("utf-8")).hexdigest().upper()
    prefix, suffix = sha1[:5], sha1[5:]
    url = f"https://api.pwnedpasswords.com/range/{prefix}"
    try:
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        hashes = (line.split(":") for line in response.text.splitlines())
        return any(suffix == h for h, count in hashes)
    except requests.RequestException:
        print("Warning: Could not reach Pwned API.")
        return False
