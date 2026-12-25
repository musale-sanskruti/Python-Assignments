def Area(l,b):
    return l*b

def main():
    length = float(input("Enter length of a rectangle : "))
    width = float(input("Enter width of a rectangle : "))

    Ans = Area(length,width)

    print("Area of rectangle is : ",Ans)

if __name__ == "__main__":
    main()