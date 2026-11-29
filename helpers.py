
# Week 5 Assignment
# Question 2: Custom Python Module

import math


def tables_needed(people, seats):
    """Calculate the number of tables required."""
    return math.ceil(people / seats)


def welcome(name):
    """Return a personalized PLP welcome message."""
    return f"Welcome to PLP, {name}!"


# Run this section only when helpers.py is executed directly
if __name__ == "__main__":
    print(tables_needed(10, 4))
