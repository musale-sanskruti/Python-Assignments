def Divisibility(No):
    if(No % 3 == 0 and No % 5 == 0):
        return "Divisible by 3 and 5"
    else:
        return "Not Divisible by 3 and 5"

def main():
    num = int(input("Enter a Number: "))

    Ans = Divisibility(num)

    print(Ans)

if __name__ == "__main__":
    main()