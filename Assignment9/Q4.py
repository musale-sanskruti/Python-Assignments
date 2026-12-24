def cube(No):
    result = None
    result = No * No * No
    return result

def main():
    num = float(input("Enter a Number: "))

    Ans = cube(num)

    print(Ans)

if __name__ == "__main__":
    main()