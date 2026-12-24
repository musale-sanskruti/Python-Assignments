def Addition(No):
    Sum = 0

    for i in range(1,No+1):
        Sum = Sum + i

    return Sum

def main():
    num = int(input("Enter a Natural Number : "))

    Ans = Addition(num)

    print("Sum of first N natural number is : ",Ans)

if __name__ == "__main__":
    main()