clients = {
    1: {"name": "Rahul", "service": "SEO", "fee": 15000, "city": "Rajkot"},
    2: {"name": "Amit", "service": "Web Design", "fee": 8000, "city": "Ahmedabad"},
    3: {"name": "Priya", "service": "Marketing", "fee": 12000, "city": "Rajkot"},
    4: {"name": "Neha", "service": "Development", "fee": 18000, "city": "Surat"},
    5: {"name": "Raj", "service": "SEO", "fee": 9000, "city": "Ahmedabad"}
}

print("Clients Paying Above 10000:")

for client in clients.values():
    if client["fee"] > 10000:
        print(client["name"], "-", client["fee"])

city_groups = {}

for client in clients.values():
    city = client["city"]

    if city not in city_groups:
        city_groups[city] = []

    city_groups[city].append(client["name"])

print("\nClients Grouped By City:")

for city, names in city_groups.items():
    print(city, ":", names)