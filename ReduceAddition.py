from functools import reduce

Add = lambda a,b : a+b

def main():
    Data = [2,4,7,8,10]

    print("Data:",Data)

    RData = reduce(Add,Data)

    print("Addition of all numbers:",RData)

if __name__ == "__main__":
    main()