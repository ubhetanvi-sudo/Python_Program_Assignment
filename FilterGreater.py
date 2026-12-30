L = lambda S : len(S)>5

def main ():
    Data = ["Python","Java","C++","Programming","Angular"]

    print("Data :",Data)
    FData = list(filter(L,Data))

    print("List of strings having length greater than 5 : ",FData)

if __name__ == "__main__" :
    main()