from functools import reduce

Min = lambda a,b : a if a<b else b

def main():
    Data = [2,4,7,8,10]

    print("Data:",Data)

    RData = reduce(Min,Data)

    print("Minimum element:",RData)

if __name__ == "__main__":
    main()