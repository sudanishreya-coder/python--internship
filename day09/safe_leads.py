
import csv

try:
    with open("leads.csv", "r") as file:

        reader = csv.reader(file)
        data = list(reader)

        if len(data) == 0:
            print("File is empty")

        elif len(data) == 1:
            print("No lead records found")

        else:
            headers = data[0]

            print("Available columns:", headers)
            print("\n----- Lead Details -----")

            for row in data[1:]:

                if len(row) < 3:
                    print("Incomplete lead record:", row)
                    continue

                name = row[0]
                email = row[1]
                budget = row[-1]

                try:
                    budget = float(budget)

                    print("\nName:", name)
                    print("Email:", email)
                    print("Budget:", budget)

                except ValueError:
                    print("\nInvalid budget for:", name)

except FileNotFoundError:
    print("Error: File not found")

except Exception as e:
    print("Error:", e)
