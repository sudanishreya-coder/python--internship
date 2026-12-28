import csv

hot_leads = []

# Read leads.csv
with open("leads.csv", "r", newline="", encoding="utf-8") as file:
    reader = csv.DictReader(file)

    for row in reader:

        if row["city"] == "Rajkot" and int(row["budget"]) > 20000:
            hot_leads.append(row)

# Write filtered leads
with open("hot_leads.csv", "w", newline="", encoding="utf-8") as file:

    fieldnames = ["name", "phone", "city", "service", "budget"]

    writer = csv.DictWriter(file, fieldnames=fieldnames)

    writer.writeheader()
    writer.writerows(hot_leads)

print("Hot leads created successfully!")
print("Total hot leads:", len(hot_leads))