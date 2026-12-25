def Calculate_Grade(Marks):
    if Marks >= 75:
        return "Distinction"
    elif Marks >= 60:
        return "First Class"
    elif Marks >= 50:
        return "Second Class"
    else:
        return "Fail"


def main():
    Marks = int(input("Enter your marks: "))
    Grade = Calculate_Grade(Marks)
    print("Grade:", Grade)


if __name__ == "__main__":
    main()