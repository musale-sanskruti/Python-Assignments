def Chk_Prime(No):

    if No <= 1:
        return "Not Prime"

    for i in range(2, No):
        if No % i == 0:
            return "Not Prime"

    return "Prime"


def main():
    num = int(input("Enter a Number: "))

    Ans = Chk_Prime(num)

    print(Ans)


if __name__ == "__main__":
    main()