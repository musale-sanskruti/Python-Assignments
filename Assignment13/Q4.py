def To_Binary(No):
    Binary = ""

    if No == 0:
        return "0"

    while No > 0:
        rem = No % 2
        Binary = str(rem) + Binary
        No = No // 2

    return Binary


def main():
    num = int(input("Enter a number: "))
    Ans = To_Binary(num)
    print("Binary equivalent:", Ans)


if __name__ == "__main__":
    main()