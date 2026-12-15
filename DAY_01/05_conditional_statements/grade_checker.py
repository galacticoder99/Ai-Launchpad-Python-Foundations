def main():
    score_text = input("Enter a score from 0 to 100: ").strip()

    try:
        score = int(score_text)
    except ValueError:
        print("Please enter a whole number.")
        return

    if score < 0 or score > 100:
        print("The score must be between 0 and 100.")
    elif score >= 90:
        print("Grade: A")
    elif score >= 80:
        print("Grade: B")
    elif score >= 70:
        print("Grade: C")
    elif score >= 60:
        print("Grade: D")
    else:
        print("Grade: F")


if __name__ == "__main__":
    main()
