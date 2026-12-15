def main():
    name = input("What is your name? ").strip()
    age_text = input("How old are you? ").strip()

    try:
        age = int(age_text)
    except ValueError:
        print("Please enter your age as a whole number.")
        return

    if not name:
        name = "there"

    print(f"Hello, {name}! Next year you will be {age + 1}.")


if __name__ == "__main__":
    main()
