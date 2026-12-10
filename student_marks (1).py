# Student Marks Calculator
# Calculates total marks, average marks, and grade for three subjects.

def main():
    print("STUDENT MARKS CALCULATOR")
    print("------------------------")

    subjects = ["Mathematics", "Python", "Chemistry"]
    marks = []

    for subject in subjects:
        while True:
            try:
                mark = float(input(f"Enter marks for {subject} (0-100): "))
                if 0 <= mark <= 100:
                    marks.append(mark)
                    break
                print("Please enter a mark between 0 and 100.")
            except ValueError:
                print("Invalid input. Please enter a number.")

    total = sum(marks)
    average = total / 3

    if average >= 80:
        grade = "A"
    elif average >= 60:
        grade = "B"
    else:
        grade = "C"

    print("\nRESULT")
    print("------")
    print(f"Total Marks   : {total:g} / 300")
    print(f"Average Marks : {average:.2f}")
    print(f"Grade         : {grade}")


if __name__ == "__main__":
    main()
