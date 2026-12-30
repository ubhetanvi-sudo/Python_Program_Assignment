Divisible = lambda No : No % 3 == 0 and No % 5 == 0

def main ():
    Data = [10,15,20,30,40,50]

    print("Data :",Data)

    FData = list(filter(Divisible,Data))

    print("Numbers divisible by 3 and 5 : ",FData)

if __name__ == "__main__" :
    main()