import random


def sum_to_n(n):
    if n <= 0:
        return 0
    return n + sum_to_n(n - 1)


number = random.randint(1, 100)
print("Random number:", number)
print("Sum from 1 to", number, "is", sum_to_n(number))