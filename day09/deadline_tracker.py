
from datetime import datetime, date

campaigns = []

n = int(input("Enter number of campaigns: "))

for i in range(n):
    print("\nCampaign", i + 1)

    name = input("Enter campaign name: ")
    end_date = input("Enter end date (YYYY-MM-DD): ")

    try:
        deadline = datetime.strptime(
            end_date, "%Y-%m-%d"
        ).date()

        campaigns.append((name, deadline))

    except ValueError:
        print("Invalid date format!")

print("\n----- Campaign Deadlines -----")

today = date.today()

for name, deadline in campaigns:
    days_left = (deadline - today).days

    print("\nCampaign:", name)

    if days_left < 0:
        print("Status: Overdue")
        print("Days overdue:", abs(days_left))

    elif days_left == 0:
        print("Status: Deadline is today!")

    else:
        print("Days left:", days_left)
        print("Status: Upcoming")
