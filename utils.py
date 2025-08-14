import random
import string

BASE62 = string.digits + string.ascii_letters

def generate_short_code(length=6):
    return ''.join(random.choice(BASE62) for _ in range(length))
