# Data Quality Testing Strategy

## Corrupt Records for Testing

### Purpose
Intentionally inject malformed records to verify:
1. Auto Loader error handling
2. Schema evolution capabilities
3. Silver layer quality checks
4. Monitoring and alerting

### Corrupt Record Types

| Type            | Example                          | Expected Behavior             |
| --------------- | -------------------------------- | ----------------------------- |
| Type mismatch   | `"customer_id": "INVALID"`       | Captured in `_rescued_data`   |
| Missing field   | No `customer_id`                 | NULL in schema                |
| Malformed JSON  | Missing `}`                      | Captured in `_corrupt_record` |
| Null values     | All fields NULL                  | Loaded as NULL                |
| Negative amount | `"order_amount": -100`           | Fails Silver quality check    |
| Invalid date    | `"order_datetime": "not-a-date"` | Captured in `_rescued_data`   |
| Extra fields    | Unexpected columns               | Captured in `_rescued_data`   |
| Empty object    | `{}`                             | All NULL values               |
| Invalid syntax  | Single quotes                    | Captured in `_corrupt_record` |
| Non-JSON        | Plain text                       | Captured in `_corrupt_record` |
### Bronze Layer Handling

**Auto Loader Configuration**:
```python
.option("columnNameOfCorruptRecord", "_corrupt_record")
.option("cloudFiles.schemaHints", "_corrupt_record string")
```

**Expected Columns**:
- `_corrupt_record`: Unparseable records
- `_rescued_data`: Type mismatches and extra fields
- `ingestion_timestamp`: When record was ingested
- `source_file`: Which file contained the record

### Silver Layer Quality Checks

**Lakeflow Expectations**:
```python
@dp.expect_or_drop("valid_amount", "order_amount > 0")
@dp.expect_or_drop("valid_customer", "customer_id IS NOT NULL")
@dp.expect_or_drop("no_corrupt_record", "_corrupt_record IS NULL")
```

**Expected Results**:
- Corrupt records: **Dropped** (not in Silver)
- Violation count: **10 records**
- Pass rate: **99%+** (10 bad out of 1000+ good)

### Monitoring Queries

**Count corrupt records**:
```sql
SELECT COUNT(*) as corrupt_count
FROM main.ecommerce.bronze_orders
WHERE _corrupt_record IS NOT NULL;
```

**Count rescued data**:
```sql
SELECT COUNT(*) as rescued_count
FROM main.ecommerce.bronze_orders
WHERE _rescued_data IS NOT NULL;
```

**Quality check violations**:
```sql
SELECT 
    expectation_name,
    SUM(num_violated_rows) as violations
FROM event_log(TABLE(main.ecommerce.silver_orders))
WHERE event_type = 'flow_progress'
GROUP BY expectation_name;
```

---

*Last updated: Day 3*
