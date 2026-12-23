# Architecture Diagrams

## High-Level Architecture

```mermaid
graph TB
    subgraph "Data Sources"
        A1[tpch_sf1 Sample Data]
        A2[Synthetic Data Generator]
        A3[Streaming Simulator]
    end
    
    subgraph "Unity Catalog: main.ecommerce"
        B1[Landing Volume]
        B2[Checkpoints Volume]
        
        subgraph "Bronze Layer"
            C1[bronze_orders]
            C2[bronze_reviews]
            C3[bronze_customers]
        end
        
        subgraph "Silver Layer"
            D1[silver_orders]
            D2[silver_reviews]
            D3[silver_customers_scd]
        end
        
        subgraph "Gold Layer"
            E1[gold_customer_clv]
            E2[gold_rfm_segments]
            E3[gold_product_analytics]
            E4[gold_review_sentiment]
            E5[gold_review_embeddings]
        end
    end
    
    subgraph "Consumption"
        F1[AI/BI Dashboard]
        F2[SQL Analytics]
        F3[Notebooks]
    end
    
    A1 --> C3
    A2 --> B1
    A3 --> B1
    B1 -->|Auto Loader| C1
    B1 -->|Auto Loader| C2
    
    C1 -->|Lakeflow| D1
    C2 -->|Lakeflow| D2
    C3 -->|Lakeflow| D3
    
    D1 --> E1
    D1 --> E2
    D2 --> E3
    D2 --> E4
    D2 --> E5
    
    E1 --> F1
    E2 --> F1
    E3 --> F1
    E4 --> F1
    E5 --> F2
    
    style C1 fill:#CD7F32
    style C2 fill:#CD7F32
    style C3 fill:#CD7F32
    style D1 fill:#C0C0C0
    style D2 fill:#C0C0C0
    style D3 fill:#C0C0C0
    style E1 fill:#FFD700
    style E2 fill:#FFD700
    style E3 fill:#FFD700
    style E4 fill:#FFD700
    style E5 fill:#FFD700
```

## Data Flow Timeline

```mermaid
sequenceDiagram
    participant Gen as Data Generator
    participant Vol as Landing Volume
    participant AL as Auto Loader
    participant Brz as Bronze Table
    participant DLT as Lakeflow Pipeline
    participant Slv as Silver Table
    participant Gld as Gold Table
    participant Dash as Dashboard
    
    Gen->>Vol: Write JSON files
    Note over Vol: /landing/orders/*.json
    
    AL->>Vol: Detect new files
    AL->>Brz: Stream ingestion
    Note over Brz: Schema evolution<br/>Corrupt record handling
    
    DLT->>Brz: Read stream
    DLT->>DLT: Apply expectations
    DLT->>Slv: Write cleaned data
    Note over Slv: Data quality: 99%+
    
    Slv->>Gld: Aggregate metrics
    Note over Gld: CLV, RFM, Sentiment
    
    Gld->>Dash: Query results
    Note over Dash: Real-time analytics
```

## CI/CD Pipeline

```mermaid
graph LR
    A[Local Dev] -->|git push| B[GitHub]
    B -->|Trigger| C[GitHub Actions]
    C -->|Validate| D{Bundle Valid?}
    D -->|Yes| E[Deploy to Dev]
    D -->|No| F[Fail Build]
    E -->|Run Tests| G{Tests Pass?}
    G -->|Yes| H[Deploy to Prod]
    G -->|No| F
    H --> I[Production]
    
    style E fill:#90EE90
    style H fill:#FFD700
    style F fill:#FF6B6B
```

---

*Last updated: Day 2*
