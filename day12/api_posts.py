import json
from utils import fetch_json

# API URL
url = "https://jsonplaceholder.typicode.com/posts"

# Fetch API data
data = fetch_json(url)

if data is not None:

    # Save response in JSON file
    with open("posts_response.json", "w") as file:
        json.dump(data, file, indent=4)

    print("Response saved successfully!")

    # Print first 5 titles
    print("\nFirst 5 Post Titles:")

    for post in data[:5]:
        print(post["title"])

else:
    print("Failed to fetch posts.")