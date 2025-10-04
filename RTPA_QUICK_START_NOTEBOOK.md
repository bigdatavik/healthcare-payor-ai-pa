# RTPA Quick Start - Databricks Notebook Instructions

## 🚀 Copy-Paste Ready Code for Databricks Notebook

Create a new notebook in Databricks and copy-paste these cells in order:

---

### Cell 1: Setup (Markdown)
```markdown
# Real-Time Prior Authorization (RTPA) - UC Tables & Functions
This notebook creates Unity Catalog tables and functions for the RTPA feature.

**What we'll do:**
1. Create 3 UC tables for PA data
2. Load 50 PA records + 20 guidelines from CSV
3. Create 5 UC Functions for PA processing
4. Test everything end-to-end
```

---

### Cell 2: Configuration (Python)
```python
# Set Catalog and Schema Parameters
CATALOG = "my_catalog"
SCHEMA = "payer_silver"

print(f"Working with catalog: {CATALOG}")
print(f"Working with schema: {SCHEMA}")
print(f"Creating RTPA tables and functions in: {CATALOG}.{SCHEMA}")
```

---

### Cell 3: Drop Existing Tables (Python)
```python
# Drop existing tables if they exist (for development)
spark.sql(f"DROP TABLE IF EXISTS {CATALOG}.{SCHEMA}.prior_authorizations")
spark.sql(f"DROP TABLE IF EXISTS {CATALOG}.{SCHEMA}.clinical_guidelines")
spark.sql(f"DROP TABLE IF EXISTS {CATALOG}.{SCHEMA}.pa_decision_log")

print("✅ Dropped existing tables (if any)")
```

---

### Cell 4: Create prior_authorizations Table (Python)
```python
sqlstr_pa_table = f"""
CREATE TABLE {CATALOG}.{SCHEMA}.prior_authorizations (
    pa_id STRING NOT NULL,
    member_id STRING NOT NULL,
    provider_id STRING,
    provider_name STRING,
    procedure_code STRING NOT NULL,
    procedure_description STRING,
    diagnosis_codes STRING,
    clinical_notes STRING,
    requested_date DATE,
    requested_timestamp TIMESTAMP,
    decision_date DATE,
    decision_timestamp TIMESTAMP,
    status STRING,
    decision STRING,
    decision_reason STRING,
    urgency STRING,
    reviewer_id STRING,
    reviewer_name STRING,
    decision_time_seconds INT,
    confidence_score DOUBLE,
    guideline_reference STRING,
    created_timestamp TIMESTAMP,
    updated_timestamp TIMESTAMP
)
COMMENT 'Prior authorization requests and decisions'
"""

spark.sql(sqlstr_pa_table)
print("✅ prior_authorizations table created")
```

---

### Cell 5: Create clinical_guidelines Table (Python)
```python
sqlstr_guidelines_table = f"""
CREATE TABLE {CATALOG}.{SCHEMA}.clinical_guidelines (
    guideline_id STRING NOT NULL,
    guideline_name STRING,
    procedure_code STRING,
    procedure_category STRING,
    criteria_text STRING,
    criteria_list ARRAY<STRING>,
    requires_review BOOLEAN,
    auto_approve_eligible BOOLEAN,
    review_timeframe_days INT,
    effective_date DATE,
    expiration_date DATE,
    guideline_source STRING,
    created_timestamp TIMESTAMP,
    updated_timestamp TIMESTAMP
)
COMMENT 'Clinical guidelines for prior authorization'
"""

spark.sql(sqlstr_guidelines_table)
print("✅ clinical_guidelines table created")
```

---

### Cell 6: Create pa_decision_log Table (Python)
```python
sqlstr_log_table = f"""
CREATE TABLE {CATALOG}.{SCHEMA}.pa_decision_log (
    decision_id STRING NOT NULL,
    pa_id STRING NOT NULL,
    decision STRING,
    decision_method STRING,
    decision_timestamp TIMESTAMP,
    decision_maker STRING,
    confidence_score DOUBLE,
    reasoning STRING,
    guidelines_checked ARRAY<STRING>,
    similar_cases_reviewed INT,
    review_time_seconds INT,
    created_timestamp TIMESTAMP
)
COMMENT 'Audit log of all PA decisions'
"""

spark.sql(sqlstr_log_table)
print("✅ pa_decision_log table created")
```

---

### Cell 7: Upload CSV Files (Markdown)
```markdown
## 📤 Upload CSV Files

**BEFORE RUNNING NEXT CELLS:**

1. In Databricks, go to **Workspace** > **Users** > **Your Email**
2. Create folder: `hospital_ai_system/data`
3. Upload these 2 CSV files from your local repo:
   - `data/prior_authorizations_sample.csv`
   - `data/clinical_guidelines_sample.csv`

**Or use DBFS:**
```python
# Alternative: Upload to DBFS
# dbutils.fs.cp("file:/Workspace/...", "dbfs:/...")
```
```

---

### Cell 8: Load Prior Authorizations Data (Python)
```python
from pyspark.sql.functions import current_timestamp, to_date, col, lit

# IMPORTANT: Update this path to where you uploaded the CSV
CSV_PATH = "/Workspace/Users/YOUR_EMAIL/hospital_ai_system/data/prior_authorizations_sample.csv"

# Read CSV file
pa_df = spark.read.csv(
    CSV_PATH,
    header=True,
    inferSchema=True
)

# Add timestamp columns
pa_df = pa_df \
    .withColumn("requested_timestamp", current_timestamp()) \
    .withColumn("decision_timestamp", current_timestamp()) \
    .withColumn("created_timestamp", current_timestamp()) \
    .withColumn("updated_timestamp", current_timestamp()) \
    .withColumn("decision_date", col("requested_date")) \
    .withColumn("confidence_score", lit(0.85)) \
    .withColumn("guideline_reference", lit(None).cast("string")) \
    .withColumn("reviewer_id", lit(None).cast("string")) \
    .withColumn("reviewer_name", lit(None).cast("string"))

# Write to table
pa_df.write.mode("append").saveAsTable(f"{CATALOG}.{SCHEMA}.prior_authorizations")

count = spark.table(f"{CATALOG}.{SCHEMA}.prior_authorizations").count()
print(f"✅ Loaded {count} prior authorization records")
```

---

### Cell 9: Load Clinical Guidelines Data (Python)
```python
from pyspark.sql.functions import when, array

# IMPORTANT: Update this path
CSV_PATH = "/Workspace/Users/YOUR_EMAIL/hospital_ai_system/data/clinical_guidelines_sample.csv"

guidelines_df = spark.read.csv(
    CSV_PATH,
    header=True,
    inferSchema=True
)

# Convert boolean strings and add columns
guidelines_df = guidelines_df \
    .withColumn("requires_review", when(col("requires_review") == "TRUE", True).otherwise(False)) \
    .withColumn("auto_approve_eligible", when(col("auto_approve_eligible") == "TRUE", True).otherwise(False)) \
    .withColumn("criteria_list", array(col("criteria_text"))) \
    .withColumn("expiration_date", lit(None).cast("date")) \
    .withColumn("guideline_source", lit("Internal")) \
    .withColumn("created_timestamp", current_timestamp()) \
    .withColumn("updated_timestamp", current_timestamp())

# Write to table
guidelines_df.write.mode("append").saveAsTable(f"{CATALOG}.{SCHEMA}.clinical_guidelines")

count = spark.table(f"{CATALOG}.{SCHEMA}.clinical_guidelines").count()
print(f"✅ Loaded {count} clinical guideline records")
```

---

### Cell 10: Verify Data (Python)
```python
# Query prior authorizations
display(spark.sql(f"""
    SELECT pa_id, member_id, procedure_code, procedure_description, 
           decision, urgency, decision_time_seconds
    FROM {CATALOG}.{SCHEMA}.prior_authorizations
    LIMIT 10
"""))

print(f"\nTotal PAs: {spark.table(f'{CATALOG}.{SCHEMA}.prior_authorizations').count()}")
print(f"Total Guidelines: {spark.table(f'{CATALOG}.{SCHEMA}.clinical_guidelines').count()}")
```

---

### Cell 11: Create check_pa_eligibility Function (Python)
```python
spark.sql(f"DROP FUNCTION IF EXISTS {CATALOG}.{SCHEMA}.check_pa_eligibility")

sqlstr = f"""
CREATE OR REPLACE FUNCTION {CATALOG}.{SCHEMA}.check_pa_eligibility(
    input_member_id STRING,
    input_service_date DATE
)
RETURNS TABLE(
    is_eligible BOOLEAN,
    plan_type STRING,
    plan_status STRING,
    coverage_effective_date DATE,
    message STRING
)
COMMENT 'Check if member is eligible for service on given date'
RETURN (
    SELECT 
        CASE 
            WHEN m.member_id IS NOT NULL 
                AND (m.plan_termination_date IS NULL OR input_service_date <= m.plan_termination_date)
                AND input_service_date >= m.plan_effective_date
            THEN TRUE 
            ELSE FALSE 
        END as is_eligible,
        m.plan_id as plan_type,
        m.plan_status,
        m.plan_effective_date as coverage_effective_date,
        CASE 
            WHEN m.member_id IS NULL THEN 'Member not found'
            WHEN m.plan_status != 'ACTIVE' THEN 'Plan not active'
            ELSE 'Active coverage'
        END as message
    FROM {CATALOG}.{SCHEMA}.members m
    WHERE m.member_id = input_member_id
    LIMIT 1
);
"""

spark.sql(sqlstr)
print("✅ check_pa_eligibility function created")

# Test it
display(spark.sql(f"SELECT * FROM {CATALOG}.{SCHEMA}.check_pa_eligibility('1001', '2024-10-15')"))
```

---

### Cell 12: Create get_similar_pa_cases Function (Python)
```python
spark.sql(f"DROP FUNCTION IF EXISTS {CATALOG}.{SCHEMA}.get_similar_pa_cases")

sqlstr = f"""
CREATE OR REPLACE FUNCTION {CATALOG}.{SCHEMA}.get_similar_pa_cases(
    input_procedure_code STRING,
    limit_count INT
)
RETURNS TABLE(
    pa_id STRING,
    decision STRING,
    decision_reason STRING,
    decision_time_seconds INT,
    similarity_score DOUBLE
)
COMMENT 'Find similar past PA cases for reference'
RETURN (
    SELECT 
        pa_id,
        decision,
        decision_reason,
        decision_time_seconds,
        1.0 as similarity_score
    FROM {CATALOG}.{SCHEMA}.prior_authorizations
    WHERE procedure_code = input_procedure_code
        AND status IN ('APPROVED', 'REVIEW_REQUIRED')
        AND decision IS NOT NULL
    ORDER BY requested_date DESC
    LIMIT limit_count
);
"""

spark.sql(sqlstr)
print("✅ get_similar_pa_cases function created")

# Test it
display(spark.sql(f"SELECT * FROM {CATALOG}.{SCHEMA}.get_similar_pa_cases('73721', 5)"))
```

---

### Cell 13: Create get_clinical_guideline Function (Python)
```python
spark.sql(f"DROP FUNCTION IF EXISTS {CATALOG}.{SCHEMA}.get_clinical_guideline")

sqlstr = f"""
CREATE OR REPLACE FUNCTION {CATALOG}.{SCHEMA}.get_clinical_guideline(
    input_procedure_code STRING
)
RETURNS TABLE(
    guideline_id STRING,
    guideline_name STRING,
    criteria_text STRING,
    requires_review BOOLEAN,
    auto_approve_eligible BOOLEAN,
    review_timeframe_days INT
)
COMMENT 'Get clinical guideline for a procedure code'
RETURN (
    SELECT 
        guideline_id,
        guideline_name,
        criteria_text,
        requires_review,
        auto_approve_eligible,
        review_timeframe_days
    FROM {CATALOG}.{SCHEMA}.clinical_guidelines
    WHERE procedure_code = input_procedure_code
        AND effective_date <= CURRENT_DATE()
        AND (expiration_date IS NULL OR expiration_date >= CURRENT_DATE())
    ORDER BY effective_date DESC
    LIMIT 1
);
"""

spark.sql(sqlstr)
print("✅ get_clinical_guideline function created")

# Test it
display(spark.sql(f"SELECT * FROM {CATALOG}.{SCHEMA}.get_clinical_guideline('73721')"))
```

---

### Cell 14: Create get_pa_analytics Function (Python)
```python
spark.sql(f"DROP FUNCTION IF EXISTS {CATALOG}.{SCHEMA}.get_pa_analytics")

sqlstr = f"""
CREATE OR REPLACE FUNCTION {CATALOG}.{SCHEMA}.get_pa_analytics(
    start_date DATE,
    end_date DATE
)
RETURNS TABLE(
    total_pas INT,
    approved INT,
    denied INT,
    pending_review INT,
    avg_decision_time_seconds DOUBLE,
    auto_approval_rate DOUBLE,
    cost_savings DOUBLE
)
COMMENT 'Get PA analytics for date range'
RETURN (
    SELECT 
        COUNT(*) as total_pas,
        SUM(CASE WHEN decision = 'APPROVE' THEN 1 ELSE 0 END) as approved,
        SUM(CASE WHEN decision = 'DENY' THEN 1 ELSE 0 END) as denied,
        SUM(CASE WHEN decision = 'PENDING_REVIEW' THEN 1 ELSE 0 END) as pending_review,
        AVG(decision_time_seconds) as avg_decision_time_seconds,
        (SUM(CASE WHEN decision_time_seconds < 30 THEN 1 ELSE 0 END) * 100.0 / COUNT(*)) as auto_approval_rate,
        (COUNT(*) * 35.0) as cost_savings
    FROM {CATALOG}.{SCHEMA}.prior_authorizations
    WHERE requested_date BETWEEN start_date AND end_date
        AND decision IS NOT NULL
);
"""

spark.sql(sqlstr)
print("✅ get_pa_analytics function created")

# Test it
display(spark.sql(f"SELECT * FROM {CATALOG}.{SCHEMA}.get_pa_analytics('2024-10-01', '2024-11-30')"))
```

---

### Cell 15: Create submit_pa_request Function (Python)
```python
spark.sql(f"DROP FUNCTION IF EXISTS {CATALOG}.{SCHEMA}.submit_pa_request")

sqlstr = f"""
CREATE OR REPLACE FUNCTION {CATALOG}.{SCHEMA}.submit_pa_request(
    input_member_id STRING,
    input_procedure_code STRING
)
RETURNS STRING
COMMENT 'Generate a new PA ID for request submission'
RETURN (
    CONCAT('PA-', input_member_id, '-', CAST(UNIX_TIMESTAMP() AS STRING))
);
"""

spark.sql(sqlstr)
print("✅ submit_pa_request function created")

# Test it
display(spark.sql(f"SELECT {CATALOG}.{SCHEMA}.submit_pa_request('1001', '73721') as new_pa_id"))
```

---

### Cell 16: Verify All Functions (Python)
```python
# List all functions
functions = spark.sql(f"SHOW FUNCTIONS IN {CATALOG}.{SCHEMA}").filter(
    col("function").contains("pa") | 
    col("function").contains("eligibility") | 
    col("function").contains("guideline")
)

print("\n✅ RTPA Functions Created:")
display(functions)

print("\n📊 Summary:")
print(f"- Tables Created: 3")
print(f"- PA Records: {spark.table(f'{CATALOG}.{SCHEMA}.prior_authorizations').count()}")
print(f"- Guidelines: {spark.table(f'{CATALOG}.{SCHEMA}.clinical_guidelines').count()}")
print(f"- Functions Created: 5")
print("\n🎉 Phase 2 Complete! Ready for Streamlit UI!")
```

---

## ✅ Quick Checklist

After running all cells, you should have:
- [x] 3 UC tables created
- [x] 50 PA records loaded
- [x] 20 clinical guidelines loaded
- [x] 5 UC Functions created and tested

**Next:** Phase 3 - Create Streamlit PA page!

---

## 🐛 Troubleshooting

**CSV File Not Found?**
```python
# Check your workspace path
display(dbutils.fs.ls("/Workspace/Users/"))
# Update CSV_PATH in cells 8 & 9 accordingly
```

**Member Table Doesn't Exist?**
```python
# The check_pa_eligibility function references the existing members table
# Make sure you ran the original notebook: define_uc_tools_payor.ipynb
# Or comment out that function for now
```

**Function Already Exists Error?**
```python
# We're using DROP FUNCTION IF EXISTS before each CREATE
# If you still see errors, run: spark.sql(f"DROP FUNCTION {CATALOG}.{SCHEMA}.function_name")
```

