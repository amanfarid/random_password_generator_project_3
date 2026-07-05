import random
import string


def generate_password(length, use_special):

    letters = string.ascii_letters
    numbers = string.digits
    special = "!@#$%^&*?"

    characters = letters + numbers

    if use_special:
        characters += special

    password = [
        random.choice(string.ascii_lowercase),
        random.choice(string.ascii_uppercase),
        random.choice(string.digits)
    ]

    if use_special:
        password.append(random.choice(special))

    while len(password) < length:
        password.append(random.choice(characters))

    random.shuffle(password)

    return "".join(password)