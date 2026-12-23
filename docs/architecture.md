# Architecture Documentation

## Overview

This document describes the technical architecture of the e-commerce lakehouse.

## Medallion Architecture

### Bronze Layer
- **Purpose**: Raw data ingestion
- **Technology**: Auto Loader (cloudFiles)
- **Schema**: Schema evolution enabled
- **Quality**: Corrupt record handling

### Silver Layer
- **Purpose**: Cleaned, validated data
- **Technology**: Lakeflow Pipelines
- **Quality**: Data expectations (drop/warn)
- **SCD**: Type 2 for customer dimension

### Gold Layer
- **Purpose**: Business metrics
- **Technology**: Materialized views
- **Metrics**: CLV, RFM, product analytics

## Data Flow

```
[Landing Zone]
    ↓ (Auto Loader)
[Bronze Tables]
    ↓ (Lakeflow Pipeline)
[Silver Tables]
    ↓ (Aggregations)
[Gold Tables]
    ↓
[Dashboard]
```

## Unity Catalog Structure

```
main (catalog)
└── ecommerce (schema)
    ├── landing (volume)
    ├── checkpoints (volume)
    ├── bronze_orders (table)
    ├── bronze_reviews (table)
    ├── silver_orders (table)
    ├── silver_reviews (table)
    ├── gold_customer_clv (table)
    └── gold_rfm_segments (table)
```

## Technology Stack

- **Compute**: Databricks Serverless
- **Storage**: Unity Catalog Volumes + Delta Tables
- **Streaming**: Auto Loader + Structured Streaming
- **Orchestration**: Lakeflow Pipelines
- **AI/ML**: Databricks AI Functions
- **CI/CD**: GitHub Actions + DAB

## Free Edition Constraints

- One SQL warehouse (2X-Small)
- One active pipeline per type
- Max 5 concurrent job tasks
- Limited compute quota per day
- One AI Search endpoint

## Design Decisions

### Why Auto Loader?
- Schema evolution without manual intervention
- Efficient incremental processing
- Built-in error handling

### Why Lakeflow Pipelines?
- Declarative data quality expectations
- Automatic dependency management
- Built-in monitoring

### Why Unity Catalog?
- Fine-grained access control
- Data lineage tracking
- Cross-workspace sharing

---

*Last updated: Day 1*