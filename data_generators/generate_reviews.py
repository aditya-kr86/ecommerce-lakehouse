# Databricks notebook source
# MAGIC %md
# MAGIC # Generate Synthetic Customer Reviews
# MAGIC
# MAGIC **Purpose**: Generate 10,000 synthetic customer reviews for testing
# MAGIC
# MAGIC **Output**: `/Volumes/ecom_lh/ecommerce/landing/reviews/*.json`
# MAGIC
# MAGIC **Schema**:
# MAGIC - review_id: Unique identifier
# MAGIC - customer_id: FK to customer (1-1500)
# MAGIC - product_id: FK to product (1-200)
# MAGIC - rating: 1-5 stars
# MAGIC - review_text: Review content
# MAGIC - review_date: ISO timestamp
# MAGIC
# MAGIC **Date**: 2026-12-24

# COMMAND ----------

from pyspark.sql import functions as F
from datetime import datetime, timedelta
import random
import json

# Configuration
NUM_REVIEWS = 10000
NUM_CUSTOMERS = 1500
NUM_PRODUCTS = 200
OUTPUT_PATH = "/Volumes/ecom_lh/ecommerce/landing/reviews/"

print(f"Configuration:")
print(f"  Reviews to generate: {NUM_REVIEWS:,}")
print(f"  Customer range: 1-{NUM_CUSTOMERS}")
print(f"  Product range: 1-{NUM_PRODUCTS}")
print(f"  Output path: {OUTPUT_PATH}")

# COMMAND ----------

# Review templates with ratings
# Format: (review_text, rating, sentiment)
REVIEW_TEMPLATES = [
    # 5-star reviews (positive)
    ("Absolutely love this product! Exceeded all my expectations.", 5, "positive"),
    ("Outstanding quality and fast shipping. Highly recommend!", 5, "positive"),
    ("Best purchase I've made this year. Worth every penny.", 5, "positive"),
    ("Excellent product, exactly as described. Very satisfied.", 5, "positive"),
    ("Amazing quality! Will definitely buy again.", 5, "positive"),
    ("Perfect! Exactly what I was looking for.", 5, "positive"),
    ("Great product, great price, great service!", 5, "positive"),
    ("Superb quality and excellent customer service.", 5, "positive"),
    ("Fantastic product! Highly recommended to everyone.", 5, "positive"),
    ("Love it! Better than I expected.", 5, "positive"),
    
    # 4-star reviews (mostly positive)
    ("Very good product. Minor issues but overall satisfied.", 4, "positive"),
    ("Good quality for the price. Would recommend.", 4, "positive"),
    ("Pretty good, does what it's supposed to do.", 4, "positive"),
    ("Nice product, delivery was a bit slow though.", 4, "positive"),
    ("Good value for money. Happy with purchase.", 4, "positive"),
    ("Solid product, meets expectations.", 4, "positive"),
    ("Good quality, slightly different from pictures.", 4, "positive"),
    ("Works well, packaging could be better.", 4, "positive"),
    
    # 3-star reviews (neutral)
    ("It's okay. Nothing special but does the job.", 3, "neutral"),
    ("Average product. Expected more for the price.", 3, "neutral"),
    ("Decent quality but not outstanding.", 3, "neutral"),
    ("It's fine. Not great, not terrible.", 3, "neutral"),
    ("Acceptable product, meets basic needs.", 3, "neutral"),
    ("Mediocre quality. Could be better.", 3, "neutral"),
    
    # 2-star reviews (negative)
    ("Disappointed with the quality. Not as advertised.", 2, "negative"),
    ("Poor quality materials. Expected better.", 2, "negative"),
    ("Not worth the money. Regret buying this.", 2, "negative"),
    ("Below average quality. Shipping took forever.", 2, "negative"),
    ("Unsatisfied with purchase. Quality issues.", 2, "negative"),
    
    # 1-star reviews (very negative)
    ("Terrible product. Complete waste of money.", 1, "negative"),
    ("Worst purchase ever. Do not buy!", 1, "negative"),
    ("Horrible quality. Broke after one use.", 1, "negative"),
    ("Awful product. Nothing like the description.", 1, "negative"),
    ("Extremely disappointed. Requesting refund.", 1, "negative"),
    ("Poor quality and terrible customer service.", 1, "negative"),
]

print(f"✅ Loaded {len(REVIEW_TEMPLATES)} review templates")
print(f"   5-star: {sum(1 for _, r, _ in REVIEW_TEMPLATES if r == 5)}")
print(f"   4-star: {sum(1 for _, r, _ in REVIEW_TEMPLATES if r == 4)}")
print(f"   3-star: {sum(1 for _, r, _ in REVIEW_TEMPLATES if r == 3)}")
print(f"   2-star: {sum(1 for _, r, _ in REVIEW_TEMPLATES if r == 2)}")
print(f"   1-star: {sum(1 for _, r, _ in REVIEW_TEMPLATES if r == 1)}")

# COMMAND ----------

# Generate review data
reviews_data = []

print("Generating reviews...")
for i in range(NUM_REVIEWS):
    # Select random template
    review_text, rating, sentiment = random.choice(REVIEW_TEMPLATES)
    
    # Generate random date within last year
    days_ago = random.randint(0, 365)
    review_date = datetime.now() - timedelta(days=days_ago)
    
    # Create review record
    review = {
        'review_id': f'REV-{i:06d}',
        'customer_id': random.randint(1, NUM_CUSTOMERS),
        'product_id': random.randint(1, NUM_PRODUCTS),
        'rating': rating,
        'review_text': review_text,
        'review_date': review_date.isoformat(),
        'sentiment': sentiment  # For validation later
    }
    
    reviews_data.append(review)
    
    # Progress indicator
    if (i + 1) % 2000 == 0:
        print(f"  Generated {i + 1:,} reviews...")

print(f"✅ Generated {len(reviews_data):,} reviews")

# COMMAND ----------

# Create DataFrame
df_reviews = spark.createDataFrame(reviews_data)

# Show schema
print("Schema:")
df_reviews.printSchema()

# Show sample
print("\nSample reviews:")
display(df_reviews.limit(10))

# Statistics
print("\nStatistics:")
df_reviews.groupBy("rating").count().orderBy("rating").show()
df_reviews.groupBy("sentiment").count().show()

print(f"\nTotal reviews: {df_reviews.count():,}")
print(f"Unique customers: {df_reviews.select('customer_id').distinct().count():,}")
print(f"Unique products: {df_reviews.select('product_id').distinct().count():,}")

# COMMAND ----------

# Write to landing volume as JSON
print(f"Writing to {OUTPUT_PATH}...")

df_reviews.write \
    .mode("overwrite") \
    .format("json") \
    .save(OUTPUT_PATH)

print("✅ Reviews written successfully!")

# Verify files
files = dbutils.fs.ls(OUTPUT_PATH)
print(f"\nFiles created: {len(files)}")
for f in files[:5]:  # Show first 5 files
    print(f"  {f.name} ({f.size:,} bytes)")