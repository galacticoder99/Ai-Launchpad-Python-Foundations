def main():
    print("Counting from 1 to 5:")
    for number in range(1, 6):
        print(number)

    print("\nA multiplication table:")
    table_number = 3
    for multiplier in range(1, 6):
        print(f"{table_number} x {multiplier} = {table_number * multiplier}")

    print("\nCountdown:")
    countdown = 3
    while countdown > 0:
        print(countdown)
        countdown -= 1
    print("Go!")


if __name__ == "__main__":
    main()
