from functools import reduce

Max = lambda a,b : a if a>b else b

def main():
    Data = [2,4,7,8,10]

    print("Data:",Data)

    RData = reduce(Max,Data)

    print("Maximum element:",RData)

if __name__ == "__main__":
    main()