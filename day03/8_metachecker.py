title=input("enter meta title:")
description = input("enter meta decription:")

print("title lenght:",len(title))
print("description length:",len(description))

if len(title)>60:
    print("Waring:title is too big")
elif len(title)<30:
    print("Waring:title is too short")
if len(description)>160:
    print("Waring:title is too big")
elif len(description)<70:
    print("Waring:title is too short")