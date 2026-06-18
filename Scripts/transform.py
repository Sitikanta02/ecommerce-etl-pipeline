import pandas as pd

df = pd.read_csv(
    "Data/ecommerce_customer_behavior_dataset.csv"
)

# Remove duplicates
df = df.drop_duplicates()

# Fill null values
df = df.fillna(0)

# Convert date column
df['Date'] = pd.to_datetime(df['Date'])

print(df.info())