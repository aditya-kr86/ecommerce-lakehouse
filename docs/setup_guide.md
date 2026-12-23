# Setup Guide

## Prerequisites

- Databricks Free Edition account
- GitHub account
- Git installed locally
- Python 3.8+ (optional, for local testing)

## Step 1: Databricks Setup

1. Sign up at https://www.databricks.com/try-databricks
2. Choose "Free Edition"
3. Verify email and complete onboarding
4. Save your workspace URL

## Step 2: Generate Access Token

1. Click profile icon → User Settings
2. Go to Developer → Access tokens
3. Generate new token (90 days)
4. Save token securely (you won't see it again!)

## Step 3: Clone Repository

```bash
git clone https://github.com/aditya-kr86/ecommerce-lakehouse.git
cd ecommerce-lakehouse
```

## Step 4: Install Databricks CLI

```bash
# macOS/Linux
curl -fsSL https://raw.githubusercontent.com/databricks/setup-cli/main/install.sh | sh

# Windows (PowerShell)
# Download from https://github.com/databricks/cli/releases
```

## Step 5: Configure Authentication

```bash
databricks configure

# Enter:
# - Host: https://your-workspace.cloud.databricks.com
# - Token: (paste your token)
```

## Step 6: Verify Setup

```bash
# Test connection
databricks workspace list /

# Should show workspace folders
```

## Step 7: Create Unity Catalog Structure

Run in Databricks SQL Editor:
```sql
CREATE CATALOG IF NOT EXISTS main;
CREATE SCHEMA IF NOT EXISTS main.ecommerce;
CREATE VOLUME IF NOT EXISTS main.ecommerce.landing;
CREATE VOLUME IF NOT EXISTS main.ecommerce.checkpoints;
```

## Troubleshooting

### Issue: "Token expired"
- Generate new token in User Settings
- Update with `databricks configure`

### Issue: "Unity Catalog not found"
- Free Edition includes Unity Catalog by default
- Check workspace settings

### Issue: "Permission denied"
- Verify you're workspace admin (default for Free Edition)

---

*Last updated: Day 1*