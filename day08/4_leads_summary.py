import csv

city_count = {}
service_count = {}

total_budget = 0

# Read leads.csv
with open("leads.csv", "r", newline="", encoding="utf-8") as file:

    reader = csv.DictReader(file)

    for row in reader:

        city = row["city"]
        service = row["service"]
        budget = int(row["budget"])

        # Count leads per city
        if city in city_count:
            city_count[city] += 1
        else:
            city_count[city] = 1

        # Count leads per service
        if service in service_count:
            service_count[service] += 1
        else:
            service_count[service] = 1

        # Calculate total budget
        total_budget += budget

# Print city summary
print("\n----- LEADS PER CITY -----")

for city, count in city_count.items():
    print(city, ":", count)

# Print service summary
print("\n----- LEADS PER SERVICE -----")

for service, count in service_count.items():
    print(service, ":", count)

# Print total budget
print("\n----- TOTAL BUDGET -----")
print("Total Budget:", total_budget)

print("\nSummary completed successfully!")