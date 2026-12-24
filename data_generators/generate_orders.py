# Databricks notebook source
# MAGIC %md
# MAGIC # Generate Synthetic Order Data
# MAGIC
# MAGIC **Purpose**: Generate 1,000 initial order records
# MAGIC
# MAGIC **Output**: `/Volumes/ecom_lh/ecommerce/landing/orders/*.json`
# MAGIC
# MAGIC **Schema**:
# MAGIC - order_id: Unique identifier
# MAGIC - customer_id: FK to customer (1-1500)
# MAGIC - order_amount: Decimal (10.00 - 500.00)
# MAGIC - order_datetime: ISO timestamp
# MAGIC - status: confirmed/shipped/delivered
# MAGIC
# MAGIC **Date**: 2026-12-24

# COMMAND ----------

from pyspark.sql import functions as F
from datetime import datetime, timedelta
import random

# Configuration
NUM_ORDERS = 1000
NUM_CUSTOMERS = 1500
MIN_AMOUNT = 10.00
MAX_AMOUNT = 500.00
OUTPUT_PATH = "/Volumes/ecom_lh/ecommerce/landing/orders/"

# Order statuses with weights
ORDER_STATUSES = [
    ('confirmed', 0.3),   # 30%
    ('shipped', 0.4),     # 40%
    ('delivered', 0.3),   # 30%
]

print(f"Configuration:")
print(f"  Orders to generate: {NUM_ORDERS:,}")
print(f"  Customer range: 1-{NUM_CUSTOMERS}")
print(f"  Amount range: ${MIN_AMOUNT:.2f} - ${MAX_AMOUNT:.2f}")
print(f"  Output path: {OUTPUT_PATH}")

# COMMAND ----------

# Generate order data
orders_data = []

print("Generating orders...")
for i in range(NUM_ORDERS):
    # Random date within last 90 days
    days_ago = random.randint(0, 90)
    order_datetime = datetime.now() - timedelta(
        days=days_ago,
        hours=random.randint(0, 23),
        minutes=random.randint(0, 59)
    )
    
    # Random order amount
    order_amount = round(random.uniform(MIN_AMOUNT, MAX_AMOUNT), 2)
    
    # Weighted random status
    status = random.choices(
        [s[0] for s in ORDER_STATUSES],
        weights=[s[1] for s in ORDER_STATUSES]
    )[0]
    
    # Create order record
    order = {
        'order_id': f'ORD-INIT-{i:06d}',
        'customer_id': random.randint(1, NUM_CUSTOMERS),
        'order_amount': order_amount,
        'order_datetime': order_datetime.isoformat(),
        'status': status
    }
    
    orders_data.append(order)
    
    # Progress indicator
    if (i + 1) % 200 == 0:
        print(f"  Generated {i + 1:,} orders...")

print(f"✅ Generated {len(orders_data):,} orders")

# COMMAND ----------

# Create DataFrame
df_orders = spark.createDataFrame(orders_data)

# Show schema
print("Schema:")
df_orders.printSchema()

# Show sample
print("\nSample orders:")
display(df_orders.limit(10))

# Statistics
print("\nStatistics:")
print("\nOrders by status:")
df_orders.groupBy("status").count().show()

print("\nOrder amount statistics:")
df_orders.select(
    F.min("order_amount").alias("min_amount"),
    F.avg("order_amount").alias("avg_amount"),
    F.max("order_amount").alias("max_amount"),
    F.sum("order_amount").alias("total_revenue")
).show()

print(f"\nTotal orders: {df_orders.count():,}")
print(f"Unique customers: {df_orders.select('customer_id').distinct().count():,}")

# COMMAND ----------

# Write to landing volume as JSON
print(f"Writing to {OUTPUT_PATH}...")

df_orders.write \
    .mode("overwrite") \
    .format("json") \
    .save(OUTPUT_PATH)

print("✅ Orders written successfully!")

# Verify files
files = dbutils.fs.ls(OUTPUT_PATH)
print(f"\nFiles created: {len(files)}")
for f in files[:5]:
    print(f"  {f.name} ({f.size:,} bytes)")

# Sample file content
print("\nSample file content:")
sample_file = files[0].path
content = dbutils.fs.head(sample_file, 500)
print(content)