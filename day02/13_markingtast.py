budget = int(input("Enter your budget: "))
city = input("Enter your city: ")
service = input("Enter service (SEO or App): ")
score = 0
if budget > 50000:
    score = score + 40
if city.lower() in ["rajkot", "ahmedabad", "surat"]:
    score = score + 30
if service.lower() in ["seo", "app"]:
    score = score + 30
print("Total Score:", score)
if score >= 70:
    print("Lead Category: Hot")
elif score >= 40:
    print("Lead Category: Warm")
else:
    print("Lead Category: Cold")