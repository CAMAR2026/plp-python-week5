
# Week 5 Assignment
# Question 1: Password Generator

import random
import string


def make_password(length=8):
    """Generate a random password using letters and digits."""

    characters = string.ascii_letters + string.digits
    password = ""

    for i in range(length):
        password += random.choice(characters)

    return password


# Generate passwords
p1 = make_password()
p2 = make_password(12)

# Display passwords and their lengths
print("Password:", p1)
print("Length:", len(p1))

print("Password:", p2)
print("Length:", len(p2))
