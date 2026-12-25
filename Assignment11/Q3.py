def Sum_Digits(No):

    Sum = 0

    if No < 0:
        No = No * -1

    while No > 0:
        digit = No % 10
        Sum = Sum + digit
        No = No // 10

    return Sum


def main():
    num = int(input("Enter a Number: "))

    Ans = Sum_Digits(num)

    print("Sum of Digits is:", Ans)


if __name__ == "__main__":
    main()