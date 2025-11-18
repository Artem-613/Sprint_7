import random
import string

def generate_random_string(length):
    letters = string.ascii_lowercase
    return ''.join(random.choice(letters) for i in range(length))

def create_random_login():
    return generate_random_string(10)

def create_random_password():
    return generate_random_string(10)

def create_random_firstname():
    return generate_random_string(10)