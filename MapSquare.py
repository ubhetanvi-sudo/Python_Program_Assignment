Square = lambda No : No ** 2

def main():
    Data=[1,2,3,4,5]

    print("Data : ",Data)
    
    MData = list(map(Square,Data))

    print("Square is :",MData)

if __name__ == "__main__":
    main()