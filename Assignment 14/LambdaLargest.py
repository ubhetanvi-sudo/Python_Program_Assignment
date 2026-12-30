ChkLargest = lambda a,b,c : a if a>b and a>c else b if b>c else c

a = int(input("Enter First Number :"))
b = int(input("Enter Second Number :"))
c = int(input("Enter Third Number :"))

print("Largest of 3 numbers is :",ChkLargest(a,b,c))