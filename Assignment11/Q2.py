def Count_Digits(No):

    count = 0

    if No == 0:
        return 1

    No = abs(No)

    while No > 0:
        No = No // 10
        count = count + 1

    return count


def main():
    num = int(input("Enter a Number: "))

    Ans = Count_Digits(num)

    print("Count of Digits is:", Ans)


if __name__ == "__main__":
    main()