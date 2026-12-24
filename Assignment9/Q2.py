def ChkGreater(No1,No2):
    if(No1 > No2):
        return No1
    else:
        return No2

def main():
    Value1 = int(input("Enter first Value : "))
    Value2 = int(input("Enter Second Value : "))

    Ans = str(ChkGreater(Value1,Value2))

    print(Ans + " is greater")

    # print(f"{Ans} is greater")

if __name__ == "__main__":
    main()