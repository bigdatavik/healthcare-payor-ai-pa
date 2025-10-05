# 🚀 RTPA Feature - Step-by-Step Execution Guide

**Branch:** `mcp_RTPA`  
**Date:** October 5, 2025  
**Estimated Time:** 30-45 minutes

---

## 📋 Prerequisites Checklist

Before starting, ensure you have:

- ✅ Databricks workspace access
- ✅ Unity Catalog enabled
- ✅ Catalog and schema created (e.g., `healthcare_payor_demo.payor_operations`)
- ✅ Databricks notebook access
- ✅ Knowledge Assistant endpoint configured
- ✅ Genie space configured
- ✅ Python environment with required packages
- ✅ `config.py` configured with your Databricks credentials

---

## 🎯 Execution Sequence Overview

```
Step 1: Setup Databricks (15-20 min)
   ↓
Step 2: Load Data & Create UC Tables (10 min)
   ↓
Step 3: Create UC Functions (5 min)
   ↓
Step 4: Upload Knowledge Assistant Content (5 min)
   ↓
Step 5: Test Streamlit App (5-10 min)
   ↓
Step 6: Demo & Validate (5 min)
```

**Total Time:** 30-45 minutes

---

## 📝 STEP 1: Setup Databricks Environment (15-20 min)

### **1.1 Open Databricks Workspace**

```bash
# Open your Databricks workspace in browser
# URL format: https://<workspace-url>.cloud.databricks.com
```

### **1.2 Create or Verify Catalog & Schema**

**Option A: Use Databricks SQL Editor**

```sql
-- Create catalog (if not exists)
CREATE CATALOG IF NOT EXISTS healthcare_payor_demo;

-- Use the catalog
USE CATALOG healthcare_payor_demo;

-- Create schema (if not exists)
CREATE SCHEMA IF NOT EXISTS payor_operations;

-- Verify
SHOW SCHEMAS IN healthcare_payor_demo;
```

**Option B: Use Databricks Notebook**

1. Go to **Workspace** → **Create** → **Notebook**
2. Name it: `RTPA_Setup`
3. Attach to a cluster (or use Serverless)
4. Run the SQL above

### **1.3 Upload CSV Files to Databricks**

**Method 1: Upload via UI (Recommended)**

1. Go to **Data** → **Add Data** → **Upload File**
2. Upload these files from your local `data/` folder:
   - `prior_authorizations_sample.csv`
   - `clinical_guidelines_sample.csv`
3. Note the uploaded paths (usually in DBFS)

**Method 2: Upload via Databricks CLI**

```bash
# From your local machine
databricks fs cp data/prior_authorizations_sample.csv dbfs:/FileStore/rtpa/prior_authorizations_sample.csv
databricks fs cp data/clinical_guidelines_sample.csv dbfs:/FileStore/rtpa/clinical_guidelines_sample.csv
```

**Method 3: Use the notebook (copy-paste data)**
- We'll handle this in Step 2 if you prefer

---

## 📊 STEP 2: Load Data & Create UC Tables (10 min)

### **2.1 Open the RTPA Notebook**

1. Go to **Workspace** → **Repos** → Your repo
2. Navigate to: `notebooks/define_rtpa_uc_tables_and_functions.ipynb`
3. Open the notebook
4. Attach to a cluster (or use Serverless)

**OR** create a new notebook and copy content from `RTPA_QUICK_START_NOTEBOOK.md`

### **2.2 Set Catalog & Schema**

**Cell 1: Configuration**

```python
# Set your catalog and schema
catalog_name = "healthcare_payor_demo"
schema_name = "payor_operations"

# Use the catalog and schema
spark.sql(f"USE CATALOG {catalog_name}")
spark.sql(f"USE SCHEMA {schema_name}")

print(f"✅ Using: {catalog_name}.{schema_name}")
```

**Run this cell** → Should see: `✅ Using: healthcare_payor_demo.payor_operations`

### **2.3 Create UC Tables**

**Cell 2: Create prior_authorizations table**

```sql
%sql
CREATE TABLE IF NOT EXISTS prior_authorizations (
  pa_id STRING,
  member_id STRING,
  provider_id STRING,
  provider_name STRING,
  procedure_code STRING,
  procedure_description STRING,
  diagnosis_codes ARRAY<STRING>,
  clinical_notes STRING,
  requested_date DATE,
  decision STRING,
  decision_reason STRING,
  urgency STRING,
  decision_time_seconds INT,
  status STRING,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP()
)
COMMENT 'Prior Authorization requests and decisions';
```

**Run this cell** → Should see: `OK`

**Cell 3: Create clinical_guidelines table**

```sql
%sql
CREATE TABLE IF NOT EXISTS clinical_guidelines (
  guideline_id STRING,
  guideline_name STRING,
  procedure_code STRING,
  procedure_category STRING,
  criteria_text STRING,
  requires_review BOOLEAN,
  auto_approve_eligible BOOLEAN,
  review_timeframe_days INT,
  effective_date DATE,
  created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP()
)
COMMENT 'Clinical guidelines for procedure authorization';
```

**Run this cell** → Should see: `OK`

**Cell 4: Create pa_decision_log table**

```sql
%sql
CREATE TABLE IF NOT EXISTS pa_decision_log (
  log_id STRING,
  pa_id STRING,
  decision STRING,
  decision_reason STRING,
  decision_time_seconds INT,
  reviewed_by STRING,
  decision_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP()
)
COMMENT 'Audit log of PA decisions';
```

**Run this cell** → Should see: `OK`

**Cell 5: Create pa_analytics_summary view**

```sql
%sql
CREATE OR REPLACE VIEW pa_analytics_summary AS
SELECT 
  DATE_TRUNC('month', requested_date) as month,
  COUNT(*) as total_requests,
  SUM(CASE WHEN decision = 'APPROVE' THEN 1 ELSE 0 END) as approved,
  SUM(CASE WHEN decision = 'DENY' THEN 1 ELSE 0 END) as denied,
  SUM(CASE WHEN decision = 'PENDING_REVIEW' THEN 1 ELSE 0 END) as pending,
  ROUND(AVG(decision_time_seconds), 2) as avg_decision_time_seconds,
  ROUND(SUM(CASE WHEN decision = 'APPROVE' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) as approval_rate_pct
FROM prior_authorizations
GROUP BY DATE_TRUNC('month', requested_date)
ORDER BY month DESC;
```

**Run this cell** → Should see: `OK`

### **2.4 Load Sample Data**

**Cell 6: Load prior_authorizations data**

```python
# Read CSV from local data folder (adjust path as needed)
pa_df = spark.read.csv(
    "dbfs:/FileStore/rtpa/prior_authorizations_sample.csv",
    header=True,
    inferSchema=True
)

# Write to UC table
pa_df.write.mode("overwrite").saveAsTable("prior_authorizations")

# Verify
count = spark.sql("SELECT COUNT(*) as count FROM prior_authorizations").collect()[0]['count']
print(f"✅ Loaded {count} prior authorization records")
```

**Run this cell** → Should see: `✅ Loaded 50 prior authorization records`

**Cell 7: Load clinical_guidelines data**

```python
# Read CSV
guidelines_df = spark.read.csv(
    "dbfs:/FileStore/rtpa/clinical_guidelines_sample.csv",
    header=True,
    inferSchema=True
)

# Write to UC table
guidelines_df.write.mode("overwrite").saveAsTable("clinical_guidelines")

# Verify
count = spark.sql("SELECT COUNT(*) as count FROM clinical_guidelines").collect()[0]['count']
print(f"✅ Loaded {count} clinical guidelines")
```

**Run this cell** → Should see: `✅ Loaded 20 clinical guidelines`

### **2.5 Verify Data**

**Cell 8: Verify tables**

```sql
%sql
-- Check prior_authorizations
SELECT * FROM prior_authorizations LIMIT 5;
```

**Cell 9: Verify guidelines**

```sql
%sql
-- Check clinical_guidelines
SELECT * FROM clinical_guidelines LIMIT 5;
```

**Cell 10: Check analytics view**

```sql
%sql
-- Check analytics
SELECT * FROM pa_analytics_summary;
```

**✅ Checkpoint:** You should see data in all tables!

---

## 🔧 STEP 3: Create UC Functions (5 min)

### **3.1 Create check_pa_eligibility Function**

**Cell 11:**

```sql
%sql
CREATE OR REPLACE FUNCTION check_pa_eligibility(
  member_id STRING,
  service_date DATE
)
RETURNS STRING
LANGUAGE PYTHON
COMMENT 'Check if member is eligible for PA on given date'
AS $$
  # Simplified eligibility check
  # In production, this would check member enrollment, benefits, etc.
  
  from datetime import datetime
  
  # Basic validation
  if not member_id or not service_date:
    return "INVALID_INPUT"
  
  # Simulate eligibility check
  # In real system, query member enrollment table
  if member_id.startswith("M"):
    return "ELIGIBLE"
  else:
    return "NOT_ELIGIBLE"
$$;
```

**Run this cell** → Should see: `OK`

### **3.2 Create check_medical_necessity Function**

**Cell 12:**

```sql
%sql
CREATE OR REPLACE FUNCTION check_medical_necessity(
  procedure_code STRING,
  diagnosis_codes ARRAY<STRING>,
  clinical_notes STRING
)
RETURNS STRUCT<meets_criteria: BOOLEAN, reason: STRING>
LANGUAGE PYTHON
COMMENT 'Evaluate if procedure meets medical necessity criteria'
AS $$
  # Simplified medical necessity check
  # In production, this would use ML model or complex rules
  
  # Check if diagnosis codes provided
  if not diagnosis_codes or len(diagnosis_codes) == 0:
    return {"meets_criteria": False, "reason": "No diagnosis codes provided"}
  
  # Check if clinical notes provided
  if not clinical_notes or len(clinical_notes) < 20:
    return {"meets_criteria": False, "reason": "Insufficient clinical documentation"}
  
  # Check for emergency keywords
  emergency_keywords = ["emergency", "urgent", "acute", "severe"]
  if any(keyword in clinical_notes.lower() for keyword in emergency_keywords):
    return {"meets_criteria": True, "reason": "Emergency/urgent medical need documented"}
  
  # Check for failed conservative treatment
  if "failed" in clinical_notes.lower() and "treatment" in clinical_notes.lower():
    return {"meets_criteria": True, "reason": "Failed conservative treatment documented"}
  
  # Default to requiring review
  return {"meets_criteria": False, "reason": "Requires clinical review"}
$$;
```

**Run this cell** → Should see: `OK`

### **3.3 Create get_similar_pa_cases Function**

**Cell 13:**

```sql
%sql
CREATE OR REPLACE FUNCTION get_similar_pa_cases(
  procedure_code STRING,
  limit_count INT
)
RETURNS TABLE(pa_id STRING, decision STRING, decision_reason STRING, decision_time_seconds INT)
COMMENT 'Find similar past PA cases for reference'
RETURN 
  SELECT 
    pa_id,
    decision,
    decision_reason,
    decision_time_seconds
  FROM prior_authorizations
  WHERE procedure_code = get_similar_pa_cases.procedure_code
    AND decision IS NOT NULL
  ORDER BY requested_date DESC
  LIMIT get_similar_pa_cases.limit_count;
```

**Run this cell** → Should see: `OK`

### **3.4 Create log_pa_decision Function**

**Cell 14:**

```sql
%sql
CREATE OR REPLACE FUNCTION log_pa_decision(
  pa_id STRING,
  decision STRING,
  decision_reason STRING,
  decision_time_seconds INT,
  reviewed_by STRING
)
RETURNS STRING
LANGUAGE PYTHON
COMMENT 'Log PA decision to audit trail'
AS $$
  import uuid
  from datetime import datetime
  
  # Generate log ID
  log_id = f"LOG-{uuid.uuid4().hex[:8].upper()}"
  
  # In production, insert into pa_decision_log table
  # For now, return success message
  return f"Decision logged: {log_id}"
$$;
```

**Run this cell** → Should see: `OK`

### **3.5 Create get_pa_analytics Function**

**Cell 15:**

```sql
%sql
CREATE OR REPLACE FUNCTION get_pa_analytics(
  start_date DATE,
  end_date DATE
)
RETURNS TABLE(
  total_requests BIGINT,
  approved BIGINT,
  denied BIGINT,
  pending BIGINT,
  avg_decision_time_seconds DOUBLE,
  approval_rate_pct DOUBLE
)
COMMENT 'Get PA analytics for date range'
RETURN
  SELECT 
    COUNT(*) as total_requests,
    SUM(CASE WHEN decision = 'APPROVE' THEN 1 ELSE 0 END) as approved,
    SUM(CASE WHEN decision = 'DENY' THEN 1 ELSE 0 END) as denied,
    SUM(CASE WHEN decision = 'PENDING_REVIEW' THEN 1 ELSE 0 END) as pending,
    ROUND(AVG(decision_time_seconds), 2) as avg_decision_time_seconds,
    ROUND(SUM(CASE WHEN decision = 'APPROVE' THEN 1 ELSE 0 END) * 100.0 / COUNT(*), 2) as approval_rate_pct
  FROM prior_authorizations
  WHERE requested_date BETWEEN get_pa_analytics.start_date AND get_pa_analytics.end_date;
```

**Run this cell** → Should see: `OK`

### **3.6 Verify Functions**

**Cell 16: Test functions**

```sql
%sql
-- Test check_pa_eligibility
SELECT check_pa_eligibility('M1001', CURRENT_DATE()) as eligibility_status;

-- Test get_similar_pa_cases
SELECT * FROM get_similar_pa_cases('73721', 5);

-- Test get_pa_analytics
SELECT * FROM get_pa_analytics('2024-01-01', '2024-12-31');
```

**Run this cell** → Should see results from all 3 functions!

**✅ Checkpoint:** All UC Functions created and working!

---

## 📚 STEP 4: Upload Knowledge Assistant Content (5 min)

### **4.1 Locate Knowledge Assistant Endpoint**

1. Go to **Serving** → **Serving Endpoints**
2. Find your Knowledge Assistant endpoint (e.g., `healthcare_knowledge_assistant`)
3. Note the endpoint name

### **4.2 Upload PA Clinical Guidelines**

**Method 1: Via Databricks UI**

1. Go to your Knowledge Assistant endpoint
2. Click **"Add Documents"** or **"Manage Content"**
3. Upload: `data/pa_clinical_guidelines.txt`
4. Wait for indexing to complete

**Method 2: Via API (if you have access)**

```python
# In a notebook cell
from databricks.sdk import WorkspaceClient

w = WorkspaceClient()

# Read file content
with open('/Workspace/Repos/<your-repo>/data/pa_clinical_guidelines.txt', 'r') as f:
    content = f.read()

# Upload to Knowledge Assistant
# (API method varies by setup - check your Knowledge Assistant docs)
```

**Method 3: Manual Copy-Paste**

1. Open `data/pa_clinical_guidelines.txt` in your local editor
2. Copy all content
3. In Knowledge Assistant UI, create new document
4. Paste content
5. Save

### **4.3 Upload PA Policies & Procedures**

Repeat the same process for:
- `data/pa_policies_procedures.txt`

### **4.4 Verify Knowledge Assistant**

**Test query in Knowledge Assistant UI:**

```
What are the criteria for MRI knee authorization?
```

**Expected response:** Should reference the guidelines from `pa_clinical_guidelines.txt`

**✅ Checkpoint:** Knowledge Assistant has PA content!

---

## 🖥️ STEP 5: Test Streamlit App (5-10 min)

### **5.1 Verify Configuration**

**Check `config.py`:**

```bash
# From your terminal
cd /Users/vik.malhotra/hospital_ai_system
cat config.py
```

**Ensure these are set:**
```python
DATABRICKS_HOST = "https://<your-workspace>.cloud.databricks.com"
DATABRICKS_TOKEN = "dapi..."
GENIE_SPACE_ID = "..."
KNOWLEDGE_ASSISTANT_ENDPOINT = "healthcare_knowledge_assistant"
UC_CATALOG = "healthcare_payor_demo"
UC_SCHEMA = "payor_operations"
```

### **5.2 Install Dependencies**

```bash
# Ensure you're in the project directory
cd /Users/vik.malhotra/hospital_ai_system

# Install/update requirements
pip install -r requirements.txt
```

### **5.3 Start Streamlit App**

**Option A: Use the start script**

```bash
chmod +x start_mcp_app.sh
./start_mcp_app.sh
```

**Option B: Manual start**

```bash
streamlit run enhanced_healthcare_payor_app_mcp.py --server.port 8501
```

**Expected output:**
```
You can now view your Streamlit app in your browser.

Local URL: http://localhost:8501
Network URL: http://192.168.x.x:8501
```

### **5.4 Open the App**

1. Open browser: `http://localhost:8501`
2. You should see the main dashboard
3. Check sidebar → Should show "🏥 Prior Authorization" in features list

### **5.5 Navigate to PA Page**

1. In sidebar, look for page navigation
2. Click on **"🏥 Prior Authorization"** page
3. You should see 4 tabs:
   - Submit PA Request
   - PA Analytics
   - Clinical Guidelines
   - Recent Decisions

**✅ Checkpoint:** Streamlit app is running with PA page!

---

## 🎬 STEP 6: Demo & Validate (5 min)

### **6.1 Test PA Submission (Tab 1)**

**Fill out the form:**

- **Member ID:** `M1001`
- **Provider ID:** `PROV-123`
- **Provider Name:** `Dr. John Smith`
- **Procedure Code:** `27130`
- **Procedure Description:** `Total Hip Replacement`
- **Diagnosis Codes:** `M16.11` (one per line)
- **Clinical Notes:** 
  ```
  Patient has severe right hip osteoarthritis with chronic pain for 12 months.
  Failed conservative treatment including PT, NSAIDs, and corticosteroid injections.
  Clinical exam shows limited ROM and significant functional impairment.
  X-rays confirm advanced joint degeneration.
  ```
- **Urgency:** `STANDARD`

**Click "Submit PA Request"**

**Expected result:**
- ✅ Progress bar shows processing
- ✅ Decision displayed (likely APPROVED)
- ✅ Decision reasoning shown
- ✅ Metrics displayed (decision time, similar cases)
- ✅ Next steps provided

### **6.2 Test PA Analytics (Tab 2)**

1. Click **"PA Analytics"** tab
2. Select date range: Last 30 days
3. Click **"Load Analytics"**

**Expected result:**
- ✅ 4 key metrics displayed (Total PAs, Approval Rate, Avg Time, Cost Savings)
- ✅ Bar chart showing PA status distribution
- ✅ Table showing top procedures

### **6.3 Test Clinical Guidelines (Tab 3)**

1. Click **"Clinical Guidelines"** tab
2. Search for: `MRI`
3. Click to expand guideline

**Expected result:**
- ✅ Guideline details displayed
- ✅ Criteria shown
- ✅ Review requirements shown

### **6.4 Test Recent Decisions (Tab 4)**

1. Click **"Recent Decisions"** tab

**Expected result:**
- ✅ Table showing recent PA decisions
- ✅ Export button available
- ✅ Data includes PA ID, procedure, decision, time

### **6.5 Test AI Agent Integration**

1. Go back to main chat page (Home)
2. Ask the AI agent:

**Query 1:**
```
Can you check if member M1001 is eligible for a prior authorization today?
```

**Expected:** Agent should call `check_pa_eligibility` function

**Query 2:**
```
What are our clinical guidelines for MRI knee procedures?
```

**Expected:** Agent should query Knowledge Assistant

**Query 3:**
```
Show me PA analytics for October 2024
```

**Expected:** Agent should call `get_pa_analytics` function

**✅ Checkpoint:** All features working end-to-end!

---

## 🎉 Success Criteria

You've successfully completed the RTPA setup if:

- ✅ **UC Tables:** 3 tables + 1 view created and populated
- ✅ **UC Functions:** 5 functions created and tested
- ✅ **Knowledge Assistant:** PA content uploaded and searchable
- ✅ **Streamlit PA Page:** All 4 tabs working
- ✅ **AI Agent:** Can answer PA-related questions
- ✅ **End-to-End Flow:** Can submit PA request and get decision

---

## 🐛 Troubleshooting

### **Issue 1: "Catalog not found"**

**Solution:**
```sql
-- Create catalog
CREATE CATALOG IF NOT EXISTS healthcare_payor_demo;
USE CATALOG healthcare_payor_demo;
```

### **Issue 2: "CSV file not found"**

**Solution:**
```bash
# Upload CSV files to DBFS
databricks fs cp data/prior_authorizations_sample.csv dbfs:/FileStore/rtpa/
databricks fs cp data/clinical_guidelines_sample.csv dbfs:/FileStore/rtpa/
```

### **Issue 3: "Function already exists"**

**Solution:**
- Use `CREATE OR REPLACE FUNCTION` instead of `CREATE FUNCTION`
- Already included in the SQL above ✅

### **Issue 4: "Knowledge Assistant not responding"**

**Solution:**
1. Check endpoint is running: **Serving** → **Endpoints**
2. Verify content uploaded: Check endpoint details
3. Wait for indexing to complete (may take 2-5 minutes)

### **Issue 5: "Streamlit page not showing"**

**Solution:**
1. Check file exists: `pages/03_🏥_Prior_Authorization.py`
2. Restart Streamlit app: `Ctrl+C` then restart
3. Clear browser cache: `Ctrl+Shift+R`

### **Issue 6: "MCP client connection error"**

**Solution:**
1. Check `config.py` has correct credentials
2. Verify Databricks token is valid
3. Check network connectivity to Databricks

---

## 📊 Quick Verification Commands

**From Databricks SQL Editor:**

```sql
-- Verify tables
USE CATALOG healthcare_payor_demo;
USE SCHEMA payor_operations;

SHOW TABLES;

-- Check record counts
SELECT 'prior_authorizations' as table_name, COUNT(*) as count FROM prior_authorizations
UNION ALL
SELECT 'clinical_guidelines', COUNT(*) FROM clinical_guidelines;

-- Verify functions
SHOW FUNCTIONS LIKE 'check_pa%';
SHOW FUNCTIONS LIKE 'get_pa%';

-- Test a function
SELECT * FROM get_pa_analytics('2024-01-01', '2024-12-31');
```

**Expected output:**
```
prior_authorizations: 50
clinical_guidelines: 20
Functions: 5 (check_pa_eligibility, check_medical_necessity, get_similar_pa_cases, log_pa_decision, get_pa_analytics)
```

---

## 📝 Next Steps After Setup

1. **Customize Data:**
   - Replace sample data with your real data
   - Update clinical guidelines to match your policies

2. **Enhance Functions:**
   - Add real eligibility checks (query enrollment table)
   - Integrate with ML models for medical necessity
   - Add more sophisticated analytics

3. **Improve UI:**
   - Add more visualizations
   - Customize branding
   - Add export features

4. **Deploy to Production:**
   - Follow `docs/RTPA_IMPLEMENTATION_GUIDE.md`
   - Set up monitoring and alerts
   - Configure access controls

---

## 📚 Reference Documents

- **Implementation Guide:** `docs/RTPA_IMPLEMENTATION_GUIDE.md`
- **Step-by-Step Guide:** `RTPA_STEP_BY_STEP_GUIDE.md`
- **Quick Reference:** `RTPA_QUICK_REFERENCE.md`
- **Quick Start Notebook:** `RTPA_QUICK_START_NOTEBOOK.md`
- **Completion Summary:** `RTPA_COMPLETION_SUMMARY.md`

---

## 🆘 Need Help?

**Common Questions:**

**Q: How long does setup take?**  
A: 30-45 minutes for first-time setup

**Q: Can I skip the sample data?**  
A: No, you need data to test the functions and UI

**Q: Do I need to restart Streamlit after creating UC functions?**  
A: No, the app dynamically calls functions via MCP

**Q: Can I use a different catalog/schema name?**  
A: Yes, just update `config.py` and the notebook variables

**Q: What if I don't have Knowledge Assistant?**  
A: The PA page will still work, but guideline search will be limited

---

## ✅ Completion Checklist

Use this to track your progress:

- [ ] **Step 1.1:** Opened Databricks workspace
- [ ] **Step 1.2:** Created/verified catalog and schema
- [ ] **Step 1.3:** Uploaded CSV files
- [ ] **Step 2.1:** Opened RTPA notebook
- [ ] **Step 2.2:** Set catalog and schema
- [ ] **Step 2.3:** Created 3 UC tables + 1 view
- [ ] **Step 2.4:** Loaded sample data (50 PAs, 20 guidelines)
- [ ] **Step 2.5:** Verified data in tables
- [ ] **Step 3.1-3.5:** Created 5 UC functions
- [ ] **Step 3.6:** Tested functions
- [ ] **Step 4.1-4.3:** Uploaded PA content to Knowledge Assistant
- [ ] **Step 4.4:** Verified Knowledge Assistant responses
- [ ] **Step 5.1:** Verified `config.py`
- [ ] **Step 5.2:** Installed dependencies
- [ ] **Step 5.3:** Started Streamlit app
- [ ] **Step 5.4:** Opened app in browser
- [ ] **Step 5.5:** Navigated to PA page
- [ ] **Step 6.1:** Tested PA submission
- [ ] **Step 6.2:** Tested PA analytics
- [ ] **Step 6.3:** Tested clinical guidelines
- [ ] **Step 6.4:** Tested recent decisions
- [ ] **Step 6.5:** Tested AI agent integration

**All done?** 🎉 **Congratulations! Your RTPA feature is live!**

---

**Last Updated:** October 5, 2025  
**Version:** 1.0  
**Branch:** `mcp_RTPA`
