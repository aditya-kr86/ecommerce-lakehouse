# Data Sources Documentation

## Sample Datasets (tpch_sf1)

### Overview
The TPC-H benchmark datasets are available in `samples.tpch_sf1.*` catalog.

### Available Tables

#### 1. samples.tpch_sf1.customer
**Purpose**: Customer master data

**Schema**:
| Column       | Type          | Description               |
| ------------ | ------------- | ------------------------- |
| c_custkey    | BIGINT        | Customer ID (Primary Key) |
| c_name       | STRING        | Customer name             |
| c_address    | STRING        | Customer address          |
| c_nationkey  | BIGINT        | Nation key (FK)           |
| c_phone      | STRING        | Phone number              |
| c_acctbal    | DECIMAL(15,2) | Account balance           |
| c_mktsegment | STRING        | Market segment            |
| c_comment    | STRING        | Comments                  |
**Row Count**: ~150,000  
**Use Case**: Customer dimension for our lakehouse

---

#### 2. samples.tpch_sf1.orders
**Purpose**: Order transactions

**Schema**:
| Column          | Type          | Description            |
| --------------- | ------------- | ---------------------- |
| o_orderkey      | BIGINT        | Order ID (Primary Key) |
| o_custkey       | BIGINT        | Customer ID (FK)       |
| o_orderstatus   | STRING        | Order status (F/O/P)   |
| o_totalprice    | DECIMAL(15,2) | Total price            |
| o_orderdate     | DATE          | Order date             |
| o_orderpriority | STRING        | Priority               |
| o_clerk         | STRING        | Clerk name             |
| o_shippriority  | INT           | Shipping priority      |
| o_comment       | STRING        | Comments               |
**Row Count**: ~1,500,000  
**Use Case**: Historical orders for analysis

---

#### 3. samples.tpch_sf1.lineitem
**Purpose**: Order line items (products)

**Schema**:
| Column          | Type          | Description           |
| --------------- | ------------- | --------------------- |
| l_orderkey      | BIGINT        | Order ID (FK)         |
| l_partkey       | BIGINT        | Product/Part ID       |
| l_suppkey       | BIGINT        | Supplier ID           |
| l_linenumber    | INT           | Line number           |
| l_quantity      | DECIMAL(15,2) | Quantity              |
| l_extendedprice | DECIMAL(15,2) | Extended price        |
| l_discount      | DECIMAL(15,2) | Discount              |
| l_tax           | DECIMAL(15,2) | Tax                   |
| l_returnflag    | STRING        | Return flag           |
| l_linestatus    | STRING        | Line status           |
| l_shipdate      | DATE          | Ship date             |
| l_commitdate    | DATE          | Commit date           |
| l_receiptdate   | DATE          | Receipt date          |
| l_shipinstruct  | STRING        | Shipping instructions |
| l_shipmode      | STRING        | Shipping mode         |
| l_comment       | STRING        | Comments              |
**Row Count**: ~6,000,000  
**Use Case**: Product-level transaction details

---

## Synthetic Datasets (To Be Generated)

### 1. Customer Reviews
**Location**: `/Volumes/main/ecommerce/landing/reviews/`  
**Format**: JSON  
**Target Size**: 10,000 records

**Schema**:
```json
{
  "review_id": "REV-000001",
  "customer_id": 123,
  "product_id": 456,
  "rating": 5,
  "review_text": "Great product!",
  "review_date": "2026-12-23T10:30:00"
}
```

**Generation**: Day 3

---

### 2. Streaming Orders
**Location**: `/Volumes/main/ecommerce/landing/orders/`  
**Format**: JSON  
**Target Size**: 1,000 initial + streaming batches

**Schema**:
```json
{
  "order_id": "ORD-000001",
  "customer_id": 123,
  "order_amount": 99.99,
  "order_datetime": "2026-12-23T10:30:00",
  "status": "confirmed"
}
```

**Generation**: Day 3-5

---

## Data Relationships

```
customer (1) ----< orders (N)
orders (1) ----< lineitem (N)
orders (1) ----< reviews (N) [synthetic]
```

## Access Verification

**Verified on**: 2026-12-23  
**Verified by**: Aditya Kumar

- [x] samples.tpch_sf1.customer accessible
- [x] samples.tpch_sf1.orders accessible
- [x] samples.tpch_sf1.lineitem accessible
- [x] Row counts verified
- [x] Schemas documented

---

*Last updated: Day 2*
