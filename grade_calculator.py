def calculate_grade(marks):
    if marks >= 90:
        return "A", "Excellent work! Keep shining "
    elif marks >= 80:
        return "B", "Very Good! Keep it up"
    elif marks >= 70:
        return "C", "Good job! You can do even better"
    elif marks >= 60:
        return "D", "You passed, but improvement needed"
    else:
        return "F", "Don't give up! Learn and try again"


# Input student name
student_name = input("Enter student name: ")

# Input validation using while loop
while True:
    try:
        marks = int(input("Enter marks (0-100): "))
        if 0 <= marks <= 100:
            break
        else:
            print("Marks must be between 0 and 100.")
    except ValueError:
        print("Invalid input. Please enter numbers only.")

# Calculate grade
grade, message = calculate_grade(marks)

# Output result
print("RESULT FOR", student_name.upper())
print("Marks:", marks, "/100")
print("Grade:", grade)
print("Message:", message)
