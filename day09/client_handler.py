
import json

clients = [
    {
        "id": 1,
        "name": "Rahul",
        "services": ["SEO", "Website"]
    },
    {
        "id": 2,
        "name": "Priya",
        "services": ["Digital Marketing", "SEO"]
    },
    {
        "id": 3,
        "name": "Amit",
        "services": ["Web Design", "Hosting"]
    },
    {
        "id": 4,
        "name": "Neha",
        "services": ["SEO", "Social Media"]
    },
    {
        "id": 5,
        "name": "Ravi",
        "services": ["Website", "Hosting"]
    }
]

# Save clients to JSON file
with open("clients.json", "w") as file:
    json.dump(clients, file, indent=4)

print("Client data saved successfully!")

# Load clients from JSON file
with open("clients.json", "r") as file:
    data = json.load(file)

print("\nExisting Clients:")
print(json.dumps(data, indent=4))

# Add new client
new_client = {
    "id": 6,
    "name": "Shreya",
    "services": ["Python", "Web Development"]
}

data.append(new_client)

# Save updated data
with open("clients.json", "w") as file:
    json.dump(data, file, indent=4)

print("\nNew client added successfully!")
print("Updated client data saved!")
