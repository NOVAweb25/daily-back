import random, string, hashlib

def generate_username():
    digits = ''.join(random.choices(string.digits, k=5))
    return "F" + digits

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def verify_password(password, hashed):
    return hashlib.sha256(password.encode()).hexdigest() == hashed
