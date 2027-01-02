
import pandas as pd
import numpy as np

# Practical 1: Create sample CSV file

np.random.seed(42)

data = {
    'campaign': np.random.choice(
        ['Google Ads', 'Facebook Ads', 'Instagram Ads',
         'YouTube Ads', 'Email Ads'], 100
    ),
    'date': pd.date_range('2026-01-01', periods=100),
    'impressions': np.random.randint(1000, 10000, 100),
    'clicks': np.random.randint(50, 500, 100),
    'spend': np.random.randint(500, 5000, 100),
    'conversions': np.random.randint(0, 100, 100)
}

df = pd.DataFrame(data)

df.to_csv('ads_data.csv', index=False)

print("ads_data.csv created successfully!")

# Practical 2: Load CSV file

df = pd.read_csv('ads_data.csv')

print("\nDataset Information:")
print(df.info())

print("\nDataset Description:")
print(df.describe())

print("\nTop 5 Campaigns by Clicks:")
top_campaigns = df.groupby('campaign')['clicks'].sum()
print(top_campaigns.sort_values(ascending=False).head(5))

# Average CPC
average_cpc = df['spend'].sum() / df['clicks'].sum()

print("\nAverage CPC:", average_cpc)

# Practical 3: Add new columns

df['CTR'] = (df['clicks'] / df['impressions']) * 100

df['CPC'] = df['spend'] / df['clicks']

df['Cost_Per_Conversion'] = (
    df['spend'] / df['conversions'].replace(0, np.nan)
)

print("\nUpdated Dataset:")
print(df.head())

# Display rows with zero conversions

print("\nRows with Zero Conversions:")
zero_conversions = df[df['conversions'] == 0]
print(zero_conversions)

# Practical 4: Save processed CSV

df.to_csv('ads_processed.csv', index=False)

print("\nProcessed data saved successfully!")
