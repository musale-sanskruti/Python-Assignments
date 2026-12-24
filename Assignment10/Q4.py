def Even(No):
    result = []

    for i in range(1,No+1):
        if(i % 2 == 0):
            result.append(i)

    return result

def main():
    num = int(input("Enter a Number : "))

    Ans = Even(num)

    print("This list of even numbers till input given is :",Ans)

if __name__ == "__main__":
    main()