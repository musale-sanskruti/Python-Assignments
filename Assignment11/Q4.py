def Reverse_Number(No):

    Reverse = 0

    while No > 0:
        digit = No % 10
        Reverse = Reverse * 10 + digit
        No = No // 10

    return Reverse


def main():
    num = int(input("Enter a Number: "))

    Ans = Reverse_Number(num)

    print("Reverse of Number is:", Ans)


if __name__ == "__main__":
    main()