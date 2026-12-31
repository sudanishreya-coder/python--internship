
from models import Campaign, SEOCampaign, SocialCampaign, Client


# Create Client 1
client1 = Client("ABC Company")

campaign1 = SEOCampaign(
    "SEO Campaign",
    "Google",
    50000,
    80000,
    25,
    3.5
)

campaign2 = SocialCampaign(
    "Instagram Marketing",
    "Instagram",
    30000,
    60000,
    1500,
    5
)

client1.add_campaign(campaign1)
client1.add_campaign(campaign2)


# Create Client 2
client2 = Client("XYZ Company")

campaign3 = SEOCampaign(
    "Website Ranking",
    "Google",
    40000,
    70000,
    30,
    2.5
)

campaign4 = SocialCampaign(
    "Facebook Ads",
    "Facebook",
    25000,
    45000,
    2000,
    4
)

client2.add_campaign(campaign3)
client2.add_campaign(campaign4)


# Create Client 3
client3 = Client("PQR Company")

campaign5 = SEOCampaign(
    "SEO Optimization",
    "Google",
    35000,
    65000,
    20,
    4.0
)

campaign6 = SocialCampaign(
    "Social Media Promotion",
    "Instagram",
    20000,
    40000,
    1000,
    6
)

client3.add_campaign(campaign5)
client3.add_campaign(campaign6)


# Print Full Summary Table
clients = [client1, client2, client3]

print("\n" + "=" * 85)
print("                    CAMPAIGN SUMMARY REPORT")
print("=" * 85)

print(
    f"{'Client':<18}"
    f"{'Campaign':<28}"
    f"{'Platform':<15}"
    f"{'Budget':<12}"
    f"{'Revenue':<12}"
)

print("-" * 85)

for client in clients:

    for campaign in client.campaigns:

        print(
            f"{client.name:<18}"
            f"{campaign.name:<28}"
            f"{campaign.platform:<15}"
            f"{campaign.budget:<12}"
            f"{campaign.revenue:<12}"
        )

    print("-" * 85)

    print(f"Total Spend   : ₹{client.total_spend()}")
    print(f"Total Revenue : ₹{client.total_revenue()}")

    print("-" * 85)

print("\nAll Clients Campaign Summary Completed!")
