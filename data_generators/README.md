# Data Generators

## Overview

Synthetic data generation scripts for the e-commerce lakehouse project.

## Scripts

### 1. generate_reviews.py
**Purpose**: Generate 10,000 synthetic customer reviews

**Output**: `/Volumes/main/ecommerce/landing/reviews/*.json`

**Usage**:
```python
# Run in Databricks notebook
%run ./generate_reviews
```

**Configuration**:
- `NUM_REVIEWS`: 10,000
- `NUM_CUSTOMERS`: 1-1,500
- `NUM_PRODUCTS`: 1-200
- Rating distribution: 1-5 stars
- Date range: Last 365 days

---

### 2. generate_orders.py
**Purpose**: Generate 1,000 initial order records

**Output**: `/Volumes/main/ecommerce/landing/orders/*.json`

**Usage**:
```python
# Run in Databricks notebook
%run ./generate_orders
```

**Configuration**:
- `NUM_ORDERS`: 1,000
- `NUM_CUSTOMERS`: 1-1,500
- Amount range: $10 - $500
- Date range: Last 90 days
- Status: confirmed (30%), shipped (40%), delivered (30%)

---

### 3. inject_corrupt_data.py
**Purpose**: Inject corrupt records for testing

**Output**: `/Volumes/main/ecommerce/landing/orders/corrupt_*.json`

**Usage**:
```python
# Run in Databricks notebook
%run ./inject_corrupt_data
```

**Corrupt Types**:
1. Type mismatch
2. Missing required fields
3. Malformed JSON
4. Null values
5. Negative amounts
6. Invalid dates
7. Extra fields
8. Empty objects

---

## Running All Generators

```python
# In Databricks notebook
%run ./generate_reviews
%run ./generate_orders
%run ./inject_corrupt_data
```

## Verification

```python
# Verify generated data
%run ./04_verify_generated_data
```

## Data Schemas

### Review Schema
```json
{
  "review_id": "REV-000001",
  "customer_id": 123,
  "product_id": 456,
  "rating": 5,
  "review_text": "Great product!",
  "review_date": "2026-12-23T10:30:00",
  "sentiment": "positive"
}
```

### Order Schema
```json
{
  "order_id": "ORD-INIT-000001",
  "customer_id": 123,
  "order_amount": 99.99,
  "order_datetime": "2026-12-23T10:30:00",
  "status": "confirmed"
}
```

## Notes

- All generators use random data
- Run generators before starting Bronze layer ingestion
- Corrupt records are intentional for testing
- Data is overwritten on each run (mode="overwrite")

---

*Last updated: Day 3*
