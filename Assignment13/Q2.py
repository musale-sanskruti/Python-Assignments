def Area_circle(r):
    Area = 3.14*r*r

    return Area

def main():
    Radius = float(input("Enter value of radius : "))

    Ans = Area_circle(Radius)

    print("Area of circle is : ",Ans)

if __name__ == "__main__":
    main()