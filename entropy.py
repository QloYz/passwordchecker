import string
import math

def password_entropy(password: str) -> float:
    pools = [
        26 if any(c.islower() for c in password) else 0,
        26 if any(c.isupper() for c in password) else 0,
        10 if any(c.isdigit() for c in password) else 0,
        len(string.punctuation) if any(c in string.punctuation for c in password) else 0
    ]
    pool = sum(pools)
    return len(password) * math.log2(pool) if pool > 0 else 0

def strength_rating(password: str) -> str:
    entropy = password_entropy(password)
    thresholds = [
        (28, "Very Weak"),
        (36, "Weak"),
        (60, "Moderate"),
        (128, "Strong")
    ]
    for limit, rating in thresholds:
        if entropy < limit:
            return rating
    return "Very Strong"
