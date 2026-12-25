def calculate(a,b):

    Add = a + b
    Minus = a - b
    Multiply = a * b

    if(b != 0):
        Divide = a/b
    else:
        Divide = "Cannot divide by zero"

    return Add,Minus,Multiply,Divide      #tuple packing


def main():
    num1 = float(input("Enter First Number : "))
    num2 = float(input("Enter Second Number : "))

    Addition,Subtraction,Multiplication,Division = calculate(num1,num2)  #tuple unpacking 

    print("Addition is ",Addition)
    print("Subtraction is ",Subtraction)
    print("Multiplication is ",Multiplication)
    print("Division is ",Division)

if __name__ == "__main__":
    main()