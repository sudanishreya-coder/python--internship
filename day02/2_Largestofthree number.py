a=int(input("Enetr first number:"))
b=int(input("Enetr second number:"))
c=int(input(("Enetr third number:")))

if a>=b and a>=c:
    print("Largest=", a)
elif b>=a and b>=c:
    print("Largest=",b)
else:
    print("Largest=",c)