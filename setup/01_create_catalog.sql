-- ============================================
-- Unity Catalog Setup for E-Commerce Lakehouse
-- ============================================
-- Purpose: Initialize catalog, schema, and volumes
-- Author: Aditya Kumar
-- Date: 2026-12-23
-- ============================================

-- Step 1: Create ecom_lh catalog (if not exists)
CREATE CATALOG IF NOT EXISTS ecom_lh
COMMENT 'ecom_lh catalog for e-commerce lakehouse project';

-- Verify catalog
SHOW CATALOGS;

-- Step 2: Create ecommerce schema
CREATE SCHEMA IF NOT EXISTS ecom_lh.ecommerce
COMMENT 'E-commerce data lakehouse - medallion architecture';

-- Verify schema
SHOW SCHEMAS IN ecom_lh;

-- Step 3: Create volumes for file storage
-- Landing zone for raw files
CREATE VOLUME IF NOT EXISTS ecom_lh.ecommerce.landing
COMMENT 'Landing zone for raw JSON files (orders, reviews)';

-- Checkpoints for streaming
CREATE VOLUME IF NOT EXISTS ecom_lh.ecommerce.checkpoints
COMMENT 'Checkpoint locations for Auto Loader and streaming queries';

-- Verify volumes
SHOW VOLUMES IN ecom_lh.ecommerce;

-- Step 4: Display catalog structure
SELECT 
    'Catalog created successfully!' as status,
    current_catalog() as current_catalog,
    current_schema() as current_schema;

-- ============================================
-- Expected Output:
-- - ecom_lh catalog exists
-- - ecom_lh.ecommerce schema exists
-- - 2 volumes created (landing, checkpoints)
-- ============================================
