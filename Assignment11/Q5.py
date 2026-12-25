def Chk_Palindrome(No):

    Original = No
    Reverse = 0

    if No < 0:
        return "Not Palindrome"

    while No > 0:
        digit = No % 10
        Reverse = Reverse * 10 + digit
        No = No // 10

    if Original == Reverse:
        return "Palindrome"
    else:
        return "Not Palindrome"


def main():
    num = int(input("Enter a Number: "))

    Ans = Chk_Palindrome(num)

    print(Ans)


if __name__ == "__main__":
    main()