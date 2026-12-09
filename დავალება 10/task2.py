def split_odd_even(*args):
    odds = [n for n in args if n % 2 != 0]
    evens = [n for n in args if n % 2 == 0]
    return odds, evens


odds, evens = split_odd_even(1, 2, 3, 4, 5, 6, -7, 0)
print(odds)
print(evens)