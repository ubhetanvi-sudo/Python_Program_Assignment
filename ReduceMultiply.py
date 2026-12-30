from functools import reduce

Multiply = lambda a,b : a*b

def main():
    Data = [2,4,7,8,10]

    print("Data:",Data)

    RData = reduce(Multiply,Data)

    print("Multiplication of all numbers:",RData)

if __name__ == "__main__":
    main()