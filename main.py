import hashlib
import requests
import math
import string
import random
from entropy import strength_rating
from pwned import pwned_check
from utils import suggest_password

with open("C:/Users/henry/Downloads/passwordchecker/common_passwords", "r") as f:
    COMMON_PASSWORDS = set(line.strip() for line in f)

def is_common_password(password: str) -> bool:
    return password in COMMON_PASSWORDS

def check_password(password: str):
    print(f"\nChecking password: {password}")
    
    if is_common_password(password):
        print("😵 This is a common password!")
    else:
        print("✅ Not found in local common password list.")
    
    if pwned_check(password):
        print("😵 This password has been compromised in a data breach!")
    else:
        print("✅ Not found in data breach.")
    
    rating = strength_rating(password)
    print(f"Password strength: {rating}")
    
    if rating in ["Very Weak", "Weak"]:
        suggestion = suggest_password()
        print(f"💡 Suggested stronger password: {suggestion}")


if __name__ == "__main__":
    while True:
        pwd = input("\nEnter a password to check (or 'quit' to exit): ").strip()
        if pwd.lower() == "quit":
            break
        check_password(pwd)

