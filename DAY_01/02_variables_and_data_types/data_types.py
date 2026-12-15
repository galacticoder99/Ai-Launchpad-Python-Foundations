def main():
    student_name = "Alex"
    age = 18
    average_score = 92.5
    is_enrolled = True
    favorite_subjects = ["math", "science", "art"]

    print(f"Name: {student_name} ({type(student_name).__name__})")
    print(f"Age: {age} ({type(age).__name__})")
    print(f"Average score: {average_score} ({type(average_score).__name__})")
    print(f"Enrolled: {is_enrolled} ({type(is_enrolled).__name__})")
    print(f"Favorite subjects: {favorite_subjects}")

    age_text = "19"
    age_from_text = int(age_text)
    print(f"Next year, age will be {age_from_text + 1}.")


if __name__ == "__main__":
    main()
