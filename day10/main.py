
from campaign import Campaign

campaign1 = Campaign("SEO Campaign", "Google", 50000, 30000, 60000)

campaign2 = Campaign("Social Media", "Instagram", 40000, 35000, 70000)

campaign3 = Campaign("Email Marketing", "Email", 30000, 20000, 25000)

print("----- CAMPAIGN 1 -----")
print(campaign1)

print("\n----- CAMPAIGN 2 -----")
print(campaign2)

print("\n----- CAMPAIGN 3 -----")
print(campaign3)

campaigns = [campaign1, campaign2, campaign3]

best_campaign = max(campaigns, key=lambda c: c.roi())

print("\n----- BEST ROI CAMPAIGN -----")
print(best_campaign)
