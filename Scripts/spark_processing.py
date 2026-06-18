from pyspark.sql import SparkSession
from pyspark.sql.functions import sum, avg, count, col

# Create Spark Session
spark = SparkSession.builder \
    .appName("EcommerceProject") \
    .getOrCreate()

# Read CSV File
df = spark.read.csv(
    "Data/ecommerce_customer_behavior_dataset.csv",
    header=True,
    inferSchema=True
)

# ==========================================
# 1. Basic Information
# ==========================================

print("\nTOTAL RECORDS")
print(df.count())

print("\nDATASET SCHEMA")
df.printSchema()

print("\nFIRST 5 ROWS")
df.show(5)

# ==========================================
# 2. Revenue by Product Category
# ==========================================

print("\nREVENUE BY PRODUCT CATEGORY")

df.groupBy("Product_Category") \
    .agg(sum("Total_Amount").alias("Revenue")) \
    .orderBy(col("Revenue").desc()) \
    .show()

# ==========================================
# 3. Revenue by City
# ==========================================

print("\nREVENUE BY CITY")

df.groupBy("City") \
    .agg(sum("Total_Amount").alias("Revenue")) \
    .orderBy(col("Revenue").desc()) \
    .show()

# ==========================================
# 4. Average Customer Rating
# ==========================================

print("\nAVERAGE CUSTOMER RATING")

df.select(
    avg("Customer_Rating").alias("Average_Rating")
).show()

# ==========================================
# 5. Most Used Payment Method
# ==========================================

print("\nPAYMENT METHOD ANALYSIS")

df.groupBy("Payment_Method") \
    .agg(count("*").alias("Transactions")) \
    .orderBy(col("Transactions").desc()) \
    .show()

# ==========================================
# 6. Returning vs New Customers
# ==========================================

print("\nRETURNING VS NEW CUSTOMERS")

df.groupBy("Is_Returning_Customer") \
    .agg(count("*").alias("Customer_Count")) \
    .show()

# ==========================================
# 7. Top 10 Highest Value Orders
# ==========================================

print("\nTOP 10 HIGHEST VALUE ORDERS")

df.select(
    "Order_ID",
    "Customer_ID",
    "Product_Category",
    "Total_Amount"
).orderBy(
    col("Total_Amount").desc()
).show(10)

# ==========================================
# 8. Average Delivery Time by Category
# ==========================================

print("\nAVERAGE DELIVERY TIME BY CATEGORY")

df.groupBy("Product_Category") \
    .agg(
        avg("Delivery_Time_Days").alias("Avg_Delivery_Days")
    ) \
    .show()

from pyspark.sql.functions import sum

revenue_df = df.groupBy("Product_Category") \
    .agg(sum("Total_Amount").alias("Revenue"))

revenue_df.write \
    .mode("overwrite") \
    .option("header", True) \
    .csv("output/revenue_by_category")

# Stop Spark Session
spark.stop()