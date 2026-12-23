-- ============================================
-- Verify Unity Catalog Structure
-- ============================================

-- 1. List all catalogs
SHOW CATALOGS;

-- 2. List schemas in ecom_lh catalog
SHOW SCHEMAS IN ecom_lh;

-- 3. List volumes in ecommerce schema
SHOW VOLUMES IN ecom_lh.ecommerce;

-- 4. Describe landing volume
DESCRIBE VOLUME ecom_lh.ecommerce.landing;

-- 5. Describe checkpoints volume
DESCRIBE VOLUME ecom_lh.ecommerce.checkpoints;

-- 6. Check current context
SELECT 
    current_catalog() as catalog,
    current_schema() as schema,
    current_user() as user;

-- 7. List all tables (should be empty for now)
SHOW TABLES IN ecom_lh.ecommerce;

-- Expected: No tables yet (we'll create them in Day 4)
