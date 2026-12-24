def square(No):
    result = None
    result = No * No
    return result

def main():
    num = int(input("Enter a Number : "))

    Ans = square(num)

    print(Ans)

if __name__ == "__main__":
    main()