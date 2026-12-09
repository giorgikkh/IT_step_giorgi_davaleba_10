import random


def split_odd_even(*args):
    odds = [n for n in args if n % 2 != 0]
    evens = [n for n in args if n % 2 == 0]
    return odds, evens


numbers = [random.randint(-100, 100) for _ in range(random.randint(5, 15))]
odds, evens = split_odd_even(*numbers)
print(numbers)
print(odds)
print(evens)