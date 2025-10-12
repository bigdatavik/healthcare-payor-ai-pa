# 🚀 RTPA Quick Start Commands

All the commands we tested to get the system up and running!

## 📊 Step 1: Setup Databricks (Already Done!)

The notebook `notebooks/define_rtpa_uc_tables_and_functions.ipynb` handles everything automatically. Just run it in Databricks!

---

## ⚙️ Step 2: Configure Application

```bash
# Navigate to project
cd /Users/vik.malhotra/healthcare-payor-ai-pa

# Verify config.py has correct settings
cat config.py | grep -E "CATALOG_NAME|SCHEMA_NAME|DATABRICKS_PROFILE"

# Should show:
# CATALOG_NAME = "rtpa_catalog"
# SCHEMA_NAME = "payor_pa"
# DATABRICKS_PROFILE = "DEFAULT_azure"
```

---

## 🧪 Step 3: Run Production Tests

```bash
# Run the automated test suite
python test_production_readiness.py

# Expected output:
# Total Tests:  11
# ✅ Passed:    11
# ❌ Failed:    0
# 📈 Pass Rate: 100.0%
# 🎉 ALL TESTS PASSED - PRODUCTION READY!
```

### What Gets Tested:

1. Databricks Workspace Connection
2. Genie MCP Server Connection
3. UC Functions MCP Server Connection (8 functions)
4. Knowledge Assistant Connection
5. Genie Query Example
6. Knowledge Assistant Query Example
7. `check_pa_eligibility` function
8. `get_clinical_guideline` function
9. `get_similar_pa_cases` function
10. `get_pa_analytics` function
11. `submit_pa_request` function

---

## 🚀 Step 4: Start Streamlit App

```bash
# Start the app (recommended)
./start_mcp_app.sh

# Or manually:
python -m streamlit run enhanced_healthcare_payor_app_mcp.py --server.port 8501
```

**Access:** http://localhost:8501

---

## 🔍 Verification Commands

### Check Databricks Tables

```sql
-- Run in Databricks SQL Editor
USE CATALOG rtpa_catalog;
USE SCHEMA payor_pa;

-- List all tables
SHOW TABLES;

-- Check data
SELECT * FROM pa_members LIMIT 5;
SELECT * FROM pa_providers LIMIT 5;
SELECT * FROM prior_authorizations LIMIT 5;
SELECT * FROM clinical_guidelines LIMIT 5;
SELECT COUNT(*) FROM pa_decision_log;
```

### Check UC Functions

```sql
-- List all functions
SHOW USER FUNCTIONS IN rtpa_catalog.payor_pa;

-- Should show 8 functions:
-- check_pa_eligibility
-- get_clinical_guideline
-- get_pa_analytics
-- get_similar_pa_cases
-- lookup_claims
-- lookup_member
-- lookup_providers
-- submit_pa_request
```

### Test UC Functions Directly

```sql
-- Test eligibility check
SELECT * FROM rtpa_catalog.payor_pa.check_pa_eligibility('1001', '2024-10-15');

-- Test clinical guideline lookup
SELECT * FROM rtpa_catalog.payor_pa.get_clinical_guideline('73721');

-- Test similar cases
SELECT * FROM rtpa_catalog.payor_pa.get_similar_pa_cases('27447', 5);

-- Test analytics
SELECT * FROM rtpa_catalog.payor_pa.get_pa_analytics('2024-09-01', '2024-10-31');

-- Test member lookup
SELECT * FROM rtpa_catalog.payor_pa.lookup_member('1001');
```

---

## 🧹 Cleanup / Reset Commands

### If You Need to Start Over

```sql
-- Drop and recreate schema (in Databricks)
DROP SCHEMA IF EXISTS rtpa_catalog.payor_pa CASCADE;
CREATE SCHEMA rtpa_catalog.payor_pa;

-- Then re-run the setup notebook
```

### Clear Python Cache

```bash
# Remove compiled Python files
cd /Users/vik.malhotra/healthcare-payor-ai-pa
find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null
find . -name "*.pyc" -delete

# Restart Streamlit
pkill -f "streamlit run"
./start_mcp_app.sh
```

---

## 📦 File Organization Commands

```bash
# Move old test/debug files to archive
mkdir -p archive/test_scripts archive/debug_logs archive/development_docs

# Archive test scripts
mv test_*.py archive/test_scripts/

# Archive debug logs
mv *_FIX.md *_STATUS.md streamlit.log archive/debug_logs/

# Archive development docs
mv *_COMPLETION_SUMMARY.md *_SELF_CONTAINED*.md archive/development_docs/
```

---

## 📊 Monitoring Commands

### Check if Streamlit is Running

```bash
# Check process
ps aux | grep streamlit

# Check port
lsof -i :8501

# Check logs
tail -f streamlit.log
```

### Check Databricks Connection

```bash
# List catalogs
databricks catalogs list

# Check workspace status
databricks workspace list /
```

---

## 🐛 Troubleshooting Commands

### If MCP Connection Fails

```bash
# Verify config
python -c "from config import *; print(f'Catalog: {CATALOG_NAME}, Schema: {SCHEMA_NAME}')"

# Test UC Functions client
python -c "from mcp_uc_functions_client import get_uc_functions_mcp_client; client = get_uc_functions_mcp_client(); print(client.get_health_status())"
```

### If Analytics Don't Load

```bash
# Test the analytics function directly
databricks sql -c "SELECT * FROM rtpa_catalog.payor_pa.get_pa_analytics('2024-01-01', '2024-12-31')"
```

### Check Genie Space

```bash
# List Genie spaces (if you have CLI access)
databricks genie spaces list
```

---

## 🎯 Quick Demo Commands

### Submit a Test PA (via Python)

```python
# In Python shell or notebook
from mcp_uc_functions_client import get_uc_functions_mcp_client

client = get_uc_functions_mcp_client()

# Check eligibility
result = client.check_pa_eligibility("1001", "2024-10-15")
print(result)

# Get guideline
result = client.get_clinical_guideline("73721")
print(result)

# Submit PA
result = client.submit_pa_request("1001", "73721")
print(result)
```

---

## 📚 All Key Files

```bash
# Core application
enhanced_healthcare_payor_app_mcp.py  # Main app
config.py                             # Configuration
pages/02_🏥_Prior_Authorization.py    # PA page

# MCP Clients
mcp_genie_client.py                   # Genie MCP
mcp_uc_functions_client.py            # UC Functions MCP
mcp_knowledge_assistant_client.py     # Knowledge Assistant

# Testing
test_production_readiness.py          # Automated test suite
TESTING.md                            # Testing guide

# Documentation
RTPA_EXECUTION_GUIDE.md              # This guide!
PA_DEMO_EXAMPLES.md                   # Demo scenarios
PA_QUICK_REFERENCE.md                 # Quick reference
PRIOR_AUTH_DEMO_GUIDE.md              # Complete demo guide

# Notebooks
notebooks/define_rtpa_uc_tables_and_functions.ipynb  # Setup notebook

# Start Scripts
start_mcp_app.sh                      # Start app
run_demo.sh                           # Run demo
```

---

## ✅ Success Indicators

Your system is working if:

```bash
# 1. Tests pass
python test_production_readiness.py
# Output: "🎉 ALL TESTS PASSED - PRODUCTION READY!"

# 2. App is accessible
curl -s http://localhost:8501/_stcore/health
# Output: "ok"

# 3. Functions exist
databricks sql -c "SHOW USER FUNCTIONS IN rtpa_catalog.payor_pa" | wc -l
# Output: 8 or more

# 4. Data exists
databricks sql -c "SELECT COUNT(*) FROM rtpa_catalog.payor_pa.prior_authorizations"
# Output: 50 or more
```

---

**Last Updated:** October 9, 2025  
**Total Setup Time:** 15-20 minutes  
**Tests Passing:** 11/11 (100%) ✅

