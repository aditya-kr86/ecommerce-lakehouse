# Architecture Documentation

## Overview

E-commerce lakehouse built on Databricks Free Edition, implementing medallion architecture with real-time streaming, data quality checks, and AI-powered analytics.

---

## Unity Catalog Structure

### Catalog Hierarchy

```
main (catalog)
└── ecommerce (schema)
    ├── Volumes
    │   ├── landing/          # Raw file ingestion
    │   └── checkpoints/      # Streaming checkpoints
    │
    ├── Bronze Layer (Raw)
    │   ├── bronze_orders
    │   ├── bronze_reviews
    │   └── bronze_customers
    │
    ├── Silver Layer (Cleaned)
    │   ├── silver_orders
    │   ├── silver_reviews
    │   └── silver_customers_scd
    │
    └── Gold Layer (Metrics)
        ├── gold_customer_clv
        ├── gold_rfm_segments
        ├── gold_product_analytics
        ├── gold_review_sentiment
        └── gold_review_embeddings
```

### Volume Details

**landing** (`main.ecommerce.landing`)
- **Purpose**: Landing zone for raw JSON files
- **Contents**: 
  - `orders/*.json` - Order transactions
  - `reviews/*.json` - Customer reviews
- **Retention**: 30 days
- **Access**: Write by ingestion jobs, Read by Auto Loader

**checkpoints** (`main.ecommerce.checkpoints`)
- **Purpose**: Streaming checkpoint storage
- **Contents**:
  - `orders/` - Order stream checkpoints
  - `reviews/` - Review stream checkpoints
  - `orders_schema/` - Auto Loader schema evolution
  - `pipeline/` - Lakeflow pipeline checkpoints
- **Retention**: 90 days
- **Access**: Read/Write by streaming jobs

---

## Medallion Architecture

### Bronze Layer (Raw Ingestion)

**Purpose**: Ingest raw data with minimal transformation

**Technology**: 
- Auto Loader (cloudFiles)
- Structured Streaming
- Delta Lake

**Features**:
- ✅ Schema evolution enabled
- ✅ Corrupt record handling (`_corrupt_record` column)
- ✅ Rescued data capture (`_rescued_data` column)
- ✅ Source file tracking
- ✅ Ingestion timestamp

**Tables**:
1. **bronze_orders**
   - Source: `/Volumes/main/ecommerce/landing/orders/*.json`
   - Trigger: `availableNow=True` (micro-batch)
   - Checkpoint: `/Volumes/main/ecommerce/checkpoints/orders`

2. **bronze_reviews**
   - Source: `/Volumes/main/ecommerce/landing/reviews/*.json`
   - Trigger: `availableNow=True`
   - Checkpoint: `/Volumes/main/ecommerce/checkpoints/reviews`

3. **bronze_customers**
   - Source: `samples.tpch_sf1.customer` (one-time load)
   - Type: Batch

---

### Silver Layer (Cleaned & Validated)

**Purpose**: Clean, validate, and enrich data

**Technology**:
- Lakeflow Pipelines
- Data Quality Expectations
- SCD Type 2

**Features**:
- ✅ Data type casting
- ✅ Null handling
- ✅ Duplicate detection
- ✅ Business rule validation
- ✅ Slowly Changing Dimensions

**Quality Expectations**:
```python
@dp.expect_or_drop("valid_amount", "order_amount > 0")
@dp.expect_or_drop("valid_customer", "customer_id IS NOT NULL")
@dp.expect("recent_data", "order_datetime >= date_sub(current_date(), 365)")
```

**Tables**:
1. **silver_orders**
   - Cleaned order transactions
   - Derived columns: `order_date`, `order_year`, `order_month`
   - Quality: 99%+ pass rate

2. **silver_reviews**
   - Cleaned customer reviews
   - Validated ratings (1-5)
   - Text normalization

3. **silver_customers_scd**
   - Customer dimension with history
   - SCD Type 2 implementation
   - Columns: `__START_AT`, `__END_AT`, `__CURRENT`

---

### Gold Layer (Business Metrics)

**Purpose**: Aggregated business metrics and analytics

**Technology**:
- Materialized Views
- AI Functions
- Aggregations

**Tables**:
1. **gold_customer_clv**
   - Customer Lifetime Value
   - Metrics: total_orders, lifetime_value, avg_order_value
   - Refresh: Daily

2. **gold_rfm_segments**
   - RFM Segmentation (Recency, Frequency, Monetary)
   - Scores: 1-5 for each dimension
   - Segments: 125 possible combinations

3. **gold_product_analytics**
   - Product performance metrics
   - Metrics: total_reviews, avg_rating, total_revenue
   - Refresh: Daily

4. **gold_review_sentiment** (AI-powered)
   - Sentiment analysis using `ai_extract()`
   - Fields: sentiment, key_themes, product_issues
   - Model: Databricks AI Functions

5. **gold_review_embeddings** (AI-powered)
   - Vector embeddings using `ai_embed()`
   - Model: databricks-bge-large-en
   - Use case: Semantic search

---

## Data Flow Diagram

```mermaid
graph TB
    A[Landing Zone<br/>UC Volumes] -->|Auto Loader| B[Bronze Layer<br/>Raw Tables]
    B -->|Lakeflow Pipeline| C[Silver Layer<br/>Cleaned Tables]
    C -->|Aggregations| D[Gold Layer<br/>Business Metrics]
    C -->|AI Functions| E[Gold Layer<br/>AI Analytics]
    D --> F[AI/BI Dashboard]
    E --> F
    
    G[Data Quality<br/>Expectations] -.->|Monitor| C
    H[Streaming<br/>Simulator] -.->|Generate| A
    
    style B fill:#CD7F32
    style C fill:#C0C0C0
    style D fill:#FFD700
    style E fill:#FFD700
```

---

## Technology Stack

### Compute
- **Serverless Notebooks**: Python/SQL execution
- **SQL Warehouse**: 2X-Small (Free Edition limit)
- **Lakeflow Pipelines**: Serverless compute

### Storage
- **Unity Catalog**: Metadata management
- **Delta Lake**: ACID transactions, time travel
- **Volumes**: File storage (JSON, checkpoints)

### Streaming
- **Auto Loader**: Incremental file ingestion
- **Structured Streaming**: Real-time processing
- **Trigger Mode**: `availableNow=True` (micro-batch)

### Data Quality
- **Lakeflow Expectations**: Declarative quality rules
- **Violation Handling**: Drop, warn, or fail
- **Monitoring**: Event log tracking

### AI/ML
- **AI Functions**: `ai_extract()`, `ai_embed()`
- **Models**: Databricks Foundation Models
- **Use Cases**: Sentiment analysis, semantic search

### CI/CD
- **Databricks Asset Bundles**: Infrastructure as code
- **GitHub Actions**: Automated deployment
- **Environments**: dev, prod

---

## Free Edition Constraints

### Compute Limits
- ✅ One SQL warehouse (2X-Small)
- ✅ Serverless notebooks (limited size)
- ✅ One active pipeline per type
- ✅ Max 5 concurrent job tasks
- ⚠️ Daily usage quota (fair use policy)

### Workarounds
1. **Streaming**: Use `trigger(availableNow=True)` instead of continuous
2. **Pipelines**: Combine bronze/silver/gold into single pipeline
3. **Data Size**: Keep datasets small (10K-100K rows)
4. **AI Functions**: Limit to 1K rows initially

---

## Design Decisions

### Why Auto Loader?
- ✅ Schema evolution without manual intervention
- ✅ Efficient incremental processing
- ✅ Built-in error handling
- ✅ Exactly-once semantics

### Why Lakeflow Pipelines?
- ✅ Declarative data quality expectations
- ✅ Automatic dependency management
- ✅ Built-in monitoring and lineage
- ✅ Simplified orchestration

### Why Unity Catalog?
- ✅ Fine-grained access control
- ✅ Data lineage tracking
- ✅ Cross-workspace sharing
- ✅ Built-in governance

### Why Delta Lake?
- ✅ ACID transactions
- ✅ Time travel
- ✅ Schema evolution
- ✅ Efficient upserts/merges

---

## Security & Governance

### Access Control
- **Catalog Level**: `USE CATALOG`
- **Schema Level**: `USE SCHEMA`
- **Table Level**: `SELECT`, `MODIFY`
- **Volume Level**: `READ VOLUME`, `WRITE VOLUME`

### PII Protection
- **Tagging**: `pii_level` tag on sensitive columns
- **Masking**: Column mask functions
- **Encryption**: At-rest and in-transit (default)

### Audit
- **Unity Catalog**: Automatic audit logging
- **Event Log**: Pipeline execution tracking
- **Query History**: SQL execution tracking

---

## Performance Optimization

### Bronze Layer
- ✅ Partition by ingestion date
- ✅ Z-order by customer_id
- ✅ Auto compaction enabled

### Silver Layer
- ✅ Partition by order_date
- ✅ Liquid clustering on customer_id
- ✅ Predictive optimization (when available)

### Gold Layer
- ✅ Materialized views for fast queries
- ✅ Incremental refresh
- ✅ Pre-aggregated metrics

---

## Monitoring & Observability

### Pipeline Monitoring
- Event log queries
- Expectation violation tracking
- Data quality metrics dashboard

### Data Freshness
- Target: <5 minutes end-to-end
- Monitoring: Ingestion timestamp tracking
- Alerting: (Future enhancement)

### Cost Tracking
- Compute usage monitoring
- Storage growth tracking
- Query cost analysis

---

**Status**: ✅ Architecture Defined  
**Last Updated**: Day 2  
**Next**: Implement Bronze Layer (Day 4)
