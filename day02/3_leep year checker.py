year=int(input("Enter year:"))
if year % 40 == 0 or (year %  4 == 0 and  year % 100 !=0):
    print("Leep year")
else:
    print("Not leep year")