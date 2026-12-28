import csv

leads = []

names = [
    "Rahul", "Amit", "Priya", "Neha", "Ravi",
    "Karan", "Pooja", "Mehul", "Riya", "Jay"
]

cities = [
    "Rajkot", "Ahmedabad", "Surat", "Vadodara", "Gandhinagar"
]

services = [
    "SEO", "Web Development", "Digital Marketing",
    "App Development", "Content Writing"
]

# Generate 100 dummy leads
for i in range(100):
    lead = {
        "name": names[i % len(names)] + str(i + 1),
        "phone": "987654" + str(1000 + i),
        "city": cities[i % len(cities)],
        "service": services[i % len(services)],
        "budget": 10000 + (i * 500)
    }

    leads.append(lead)

# Write data into CSV
with open("leads.csv", "w", newline="", encoding="utf-8") as file:
    fieldnames = ["name", "phone", "city", "service", "budget"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(leads)

print("100 leads created successfully!")

# Read CSV using DictReader
with open("leads.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:
        print(row)