def factorial(No):
    result = 1

    for i in range(No,1,-1):
        
        result = result * (i)

    return result

def main():
    num = int(input("Enter a Number : "))

    Ans = factorial(num)

    print("Factorial of Number is : ",Ans)

if __name__ == "__main__":
    main()
