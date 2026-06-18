import pandas as pd
from sqlalchemy import create_engine

# Read CSV
df = pd.read_csv(
    r"Data\ecommerce_customer_behavior_dataset.csv"
)

print("Rows in dataset:", len(df))

# Rename columns
df = df.rename(columns={
    "Order_ID": "order_id",
    "Customer_ID": "customer_id",
    "Date": "order_date",
    "Age": "age",
    "Gender": "gender",
    "City": "city",
    "Product_Category": "product_category",
    "Unit_Price": "unit_price",
    "Quantity": "quantity",
    "Discount_Amount": "discount",
    "Total_Amount": "total_amount",
    "Payment_Method": "payment_method",
    "Device_Type": "device_type",
    "Session_Duration_Minutes": "session_duration",
    "Pages_Viewed": "pages_viewed",
    "Is_Returning_Customer": "is_returning_customer",
    "Delivery_Time_Days": "delivery_time",
    "Customer_Rating": "customer_rating"
})

# Convert date column
df["order_date"] = pd.to_datetime(df["order_date"])

# PostgreSQL connection
engine = create_engine(
    "postgresql://postgres:Sinu%401206@localhost:5432/ecommerce"
)

# Load data
df.to_sql(
    "customer_behavior",
    engine,
    if_exists="append",
    index=False
)

print("Data Loaded Successfully!")