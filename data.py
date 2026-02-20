import random
import string


def email():
    email = 'test_email@yandex.ru'
    return email

def generating_credentials():
    def generate_random_string(length):
        letters = string.ascii_lowercase
        random_string = ''.join(random.choice(letters) for i in range(length))
        return random_string
    email = generate_random_string(10)
    password = generate_random_string(10)
    name = generate_random_string(10)
    payload = {
        "email": f'{email}@yandex.ru',
        "password": password,
        "name": name
    }
    return payload

def ingredients():
    data = {"ingredients": [
                            "61c0c5a71d1f82001bdaaa6d",
                            "61c0c5a71d1f82001bdaaa6f"
                            ]
    }
    return data
