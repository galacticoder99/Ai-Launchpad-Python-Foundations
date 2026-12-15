def main():
    first_number = 17
    second_number = 5

    print(f"Addition: {first_number} + {second_number} = {first_number + second_number}")
    print(f"Subtraction: {first_number} - {second_number} = {first_number - second_number}")
    print(f"Multiplication: {first_number} * {second_number} = {first_number * second_number}")
    print(f"Division: {first_number} / {second_number} = {first_number / second_number}")
    print(f"Floor division: {first_number} // {second_number} = {first_number // second_number}")
    print(f"Remainder: {first_number} % {second_number} = {first_number % second_number}")

    is_larger = first_number > second_number
    is_positive = first_number > 0
    print(f"First number is larger: {is_larger}")
    print(f"Both numbers are positive: {is_positive and second_number > 0}")


if __name__ == "__main__":
    main()
