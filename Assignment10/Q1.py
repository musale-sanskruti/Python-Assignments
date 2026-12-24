def table(No):
    # result = []
    
    for i in range(1,11):
        result = No*i
        print(result)

        # result.append(No * i)

    # return result

def main():
    num = int(input("Enter a Number: "))
    table(num)

    # Ans = table(num)
    # print(Ans)

if __name__ == "__main__":
    main()
