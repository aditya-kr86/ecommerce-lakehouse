# 🛒 E-Commerce Lakehouse on Databricks

> Real-time analytics platform built on Databricks Free Edition

## 🎯 Project Overview

A production-grade data lakehouse demonstrating:
- **Medallion Architecture** (Bronze → Silver → Gold)
- **Real-time Streaming** with Auto Loader
- **Data Quality** with Lakeflow Pipelines
- **AI Analytics** (sentiment analysis, semantic search)
- **Unity Catalog Governance** (PII masking, ABAC)
- **Full CI/CD** with GitHub Actions

## 🏗️ Architecture

```
Landing Zone → Bronze → Silver → Gold → Dashboard
    ↓           ↓        ↓        ↓
  Volumes   Auto Loader  DQ    Metrics
```

## 📊 Current Status

### Week 1: Foundation ✅ (In Progress)
- [x] Day 1: Environment setup
- [x] Day 2: Unity Catalog structure
- [ ] Day 3: Data generation
- [ ] Day 4: Bronze layer
- [ ] Day 5: Streaming simulator

### Week 2: Silver Layer (Planned)
### Week 3: AI + Governance (Planned)
### Week 4: CI/CD + Launch (Planned)

## 🚀 Quick Start

```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/ecommerce-lakehouse.git
cd ecommerce-lakehouse

# Install Databricks CLI (coming soon)
# Deploy to Databricks (coming soon)
```

## 📁 Project Structure

```
ecommerce-lakehouse/
├── src/
│   ├── bronze/      # Auto Loader ingestion
│   ├── silver/      # Lakeflow pipelines
│   └── gold/        # Business metrics
├── data_generators/ # Synthetic data
├── tests/           # Unit & integration tests
├── docs/            # Documentation
└── setup/           # Setup scripts
```

## 🛠️ Tech Stack

- **Platform**: Databricks Free Edition
- **Storage**: Unity Catalog (Volumes + Tables)
- **Compute**: Serverless
- **Language**: Python + SQL
- **CI/CD**: GitHub Actions + Databricks Asset Bundles

## 📚 Documentation

- [Architecture](docs/architecture.md) (coming soon)
- [Setup Guide](docs/setup_guide.md) (coming soon)
- [Demo Script](docs/demo_script.md) (coming soon)

## 🎓 Learning Goals

1. Master medallion architecture patterns
2. Implement real-time streaming with Auto Loader
3. Build data quality checks with Lakeflow
4. Apply Unity Catalog governance
5. Integrate AI/ML with Databricks AI Functions
6. Deploy with CI/CD best practices

## 📈 Progress Tracking

- **Commits**: 1 / 50-100 target
- **Days Completed**: 1 / 20
- **Features**: 0 / 15

## 🤝 About

Built as a portfolio project to demonstrate modern data engineering practices on Databricks.

**Author**: Aditya Kumat  
**LinkedIn**: https://www.linkedin.com/in/aditya-kr86/    
**Started**: December 22, 2026

---

⭐ Star this repo if you find it helpful!