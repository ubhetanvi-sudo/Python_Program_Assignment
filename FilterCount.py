Even = lambda No : No % 2 == 0

def main ():
    Data = [1,2,3,4,5,6,7,8,9,10]

    print("Data :",Data)
    FData = list(filter(Even,Data))

    print("Even numbers fron Data : ",len(FData))

if __name__ == "__main__" :
    main()