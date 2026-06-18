import pandas as pd

df = pd.read_csv(
    "Data/ecommerce_customer_behavior_dataset.csv"
)

print(df.head())
print(df.shape)
print(df.columns)