# Databricks notebook source
# MAGIC %md
# MAGIC # Inject Corrupt Records for Testing
# MAGIC
# MAGIC **Purpose**: Add intentionally malformed records to test data quality
# MAGIC
# MAGIC **Output**: `/Volumes/ecom_lh/ecommerce/landing/orders/corrupt_*.json`
# MAGIC
# MAGIC **Corrupt Record Types**:
# MAGIC 1. Type mismatch (string in numeric field)
# MAGIC 2. Missing required fields
# MAGIC 3. Malformed JSON syntax
# MAGIC 4. Null values in required fields
# MAGIC 5. Negative amounts
# MAGIC 6. Invalid date formats
# MAGIC
# MAGIC **Date**: 2026-12-24

# COMMAND ----------

# Corrupt record examples
CORRUPT_RECORDS = [
    # 1. Type mismatch - string in numeric field
    {
        "record": '{"order_id": "BAD-001", "customer_id": "INVALID_STRING", "order_amount": "not_a_number", "order_datetime": "2026-12-23T10:00:00", "status": "confirmed"}',
        "issue": "Type mismatch: customer_id and order_amount should be numeric"
    },
    
    # 2. Missing required field (customer_id)
    {
        "record": '{"order_id": "BAD-002", "order_amount": 100.00, "order_datetime": "2026-12-23T10:00:00", "status": "confirmed"}',
        "issue": "Missing required field: customer_id"
    },
    
    # 3. Malformed JSON - missing closing brace
    {
        "record": '{"order_id": "BAD-003", "customer_id": 123, "order_amount": 50.00',
        "issue": "Malformed JSON: missing closing brace"
    },
    
    # 4. Null values in required fields
    {
        "record": '{"order_id": null, "customer_id": null, "order_amount": null, "order_datetime": null, "status": null}',
        "issue": "Null values in all fields"
    },
    
    # 5. Negative amount
    {
        "record": '{"order_id": "BAD-005", "customer_id": 456, "order_amount": -100.00, "order_datetime": "2026-12-23T10:00:00", "status": "confirmed"}',
        "issue": "Negative order amount"
    },
    
    # 6. Invalid date format
    {
        "record": '{"order_id": "BAD-006", "customer_id": 789, "order_amount": 75.00, "order_datetime": "not-a-date", "status": "confirmed"}',
        "issue": "Invalid date format"
    },
    
    # 7. Extra unexpected fields
    {
        "record": '{"order_id": "BAD-007", "customer_id": 999, "order_amount": 50.00, "order_datetime": "2026-12-23T10:00:00", "status": "confirmed", "unexpected_field": "should_not_be_here", "another_bad_field": 12345}',
        "issue": "Extra unexpected fields"
    },
    
    # 8. Empty JSON object
    {
        "record": '{}',
        "issue": "Empty JSON object"
    },
    
    # 9. Invalid JSON - single quotes instead of double
    {
        "record": "{'order_id': 'BAD-009', 'customer_id': 111, 'order_amount': 25.00}",
        "issue": "Invalid JSON: single quotes instead of double quotes"
    },
    
    # 10. Completely invalid text
    {
        "record": 'This is not JSON at all, just random text!',
        "issue": "Not JSON format"
    },
]

print(f"✅ Defined {len(CORRUPT_RECORDS)} corrupt record types")
for i, rec in enumerate(CORRUPT_RECORDS, 1):
    print(f"  {i}. {rec['issue']}")

# COMMAND ----------

OUTPUT_PATH = "/Volumes/ecom_lh/ecommerce/landing/orders/"

print(f"Writing corrupt records to {OUTPUT_PATH}...")

for i, corrupt in enumerate(CORRUPT_RECORDS):
    filename = f"corrupt_{i:02d}.json"
    filepath = f"{OUTPUT_PATH}{filename}"
    
    # Write corrupt record
    dbutils.fs.put(filepath, corrupt['record'], overwrite=True)
    
    print(f"  ✅ {filename}: {corrupt['issue']}")

print(f"\n✅ Injected {len(CORRUPT_RECORDS)} corrupt records")

# COMMAND ----------

print("Files in orders directory:")
files = dbutils.fs.ls(OUTPUT_PATH)

corrupt_files = [f for f in files if 'corrupt' in f.name]
valid_files = [f for f in files if 'corrupt' not in f.name]

print(f"\nValid files: {len(valid_files)}")
print(f"Corrupt files: {len(corrupt_files)}")

print("\nCorrupt files:")
for f in corrupt_files:
    print(f"  {f.name} ({f.size} bytes)")
    
# Show content of first corrupt file
if corrupt_files:
    print(f"\nSample corrupt file content:")
    print(dbutils.fs.head(corrupt_files[0].path, 200))

# COMMAND ----------

# MAGIC %md
# MAGIC ## Expected Behavior in Bronze Layer
# MAGIC
# MAGIC When Auto Loader processes these files:
# MAGIC
# MAGIC 1. **Type mismatches** → Captured in `_rescued_data` column
# MAGIC 2. **Missing fields** → Null values in schema
# MAGIC 3. **Malformed JSON** → Captured in `_corrupt_record` column
# MAGIC 4. **Null values** → Loaded as NULL
# MAGIC 5. **Negative amounts** → Loaded (will fail Silver quality check)
# MAGIC 6. **Invalid dates** → Captured in `_rescued_data`
# MAGIC 7. **Extra fields** → Captured in `_rescued_data`
# MAGIC 8. **Empty objects** → Loaded with all NULL values
# MAGIC 9. **Invalid JSON syntax** → Captured in `_corrupt_record`
# MAGIC 10. **Non-JSON text** → Captured in `_corrupt_record`
# MAGIC
# MAGIC **Silver Layer Quality Checks** will drop/flag:
# MAGIC - Negative amounts (`order_amount > 0`)
# MAGIC - NULL customer_id (`customer_id IS NOT NULL`)
# MAGIC - Records with `_corrupt_record` IS NOT NULL