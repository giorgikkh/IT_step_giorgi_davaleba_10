def sum_user_numbers():
    while True:
        raw = input("How many numbers do you want to enter? ").strip()
        try:
            times = int(raw)
            break
        except ValueError:
            print("Invalid input, please enter a whole number.")

    if times < 0:
        print("You entered a number less than 0, so there will be 5 number inputs.")
        times = 5

    total = 0
    count = 0

    while count < times:
        raw = input(f"Enter number {count + 1} of {times}: ").strip()
        try:
            try:
                number = int(raw)
            except ValueError:
                number = float(raw)
        except ValueError:
            print("Invalid input, please enter a valid number.")
            continue

        total += number
        count += 1

    return total


result = sum_user_numbers()
print("Sum:", result)