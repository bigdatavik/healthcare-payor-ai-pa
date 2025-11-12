# 🚀 RTPA Quick Start Commands

All the commands we tested to get the system up and running!

## 🚀 Quick Deploy (After Config Changes)

**After updating `config.py` or any code:**

```bash
./deploy.sh
```

That's it! One simple command to redeploy to Databricks Apps.

---

## 📊 Step 1: Setup Databricks (Already Done!)

The notebook `notebooks/define_rtpa_uc_tables_and_functions.ipynb` handles everything automatically. Just run it in Databricks!

---

## ⚙️ Step 2: Configure Application

```bash
# Navigate to project
cd /Users/vik.malhotra/healthcare-payor-ai-pa

# Verify config.py has correct settings
cat config.py | grep -E "CATALOG_NAME|SCHEMA_NAME|DATABRICKS_PROFILE|MAS_ENDPOINT"

# Should show:
# CATALOG_NAME = "rtpa_catalog"
# SCHEMA_NAME = "payor_pa"
# DATABRICKS_PROFILE = "DEFAULT_azure"
# MAS_ENDPOINT_NAME = "mas-xxxx-endpoint"
# MAS_MODEL_NAME = "mas-xxxx-endpoint"
```

---

## 🧪 Step 3: Run Production Tests

```bash
# Run the automated test suite
python tests/test_production_readiness.py

# Expected output:
# Total Tests:  9
# ✅ Passed:    9
# ❌ Failed:    0
# 📈 Pass Rate: 100.0%
# 🎉 ALL TESTS PASSED - PRODUCTION READY!
```

### What Gets Tested:

1. Databricks Workspace Connection
2. MAS Endpoint Connection (Genie, UC Functions, Knowledge Assistant)
3. MAS Data Queries (UC Functions)
4. MAS Policy Queries (Knowledge Assistant)
5. MAS Analytics Queries (Genie)
6. PA Eligibility Check Scenario
7. Clinical Guidelines Lookup
8. Similar Cases Search
9. Complete PA Request Flow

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

### If MAS Connection Fails

```bash
# Verify config
python -c "from config import *; print(f'Catalog: {CATALOG_NAME}, Schema: {SCHEMA_NAME}, MAS: {MAS_ENDPOINT_NAME}')"

# Test MAS client
python -c "from mcp_mas_client import get_mas_client; client = get_mas_client(); print(client.get_health_status())"

# Test MAS query
python -c "from mcp_mas_client import get_mas_client; client = get_mas_client(); print(client.query_mas('What is the current approval rate?'))"
```

### If Analytics Don't Load

```bash
# Test the analytics function directly
databricks sql -c "SELECT * FROM rtpa_catalog.payor_pa.get_pa_analytics('2024-01-01', '2024-12-31')"

# Or via MAS
python -c "from mcp_mas_client import get_mas_client; client = get_mas_client(); print(client.query_mas('Show me PA analytics for the last 30 days'))"
```

---

## 🎯 Quick Demo Commands

### Submit a Test PA (via MAS)

```python
# In Python shell or notebook
from mcp_mas_client import get_mas_client

client = get_mas_client()

# Check eligibility (natural language)
result = client.query_mas("Check prior authorization eligibility for member ID 1001 for service date 2024-10-15")
print(result)

# Get guideline
result = client.query_mas("Get clinical guideline for procedure code 73721")
print(result)

# Submit PA
result = client.query_mas("Submit a new PA request for member 1001, procedure code 73721")
print(result)

# Analytics query
result = client.query_mas("What is the current PA approval rate?")
print(result)
```

---

## 📚 All Key Files

```bash
# Core application
enhanced_healthcare_payor_app_mcp.py  # Main app
config.py                             # Configuration
pages/02_🏥_Prior_Authorization.py    # PA page

# MAS Client
mcp_mas_client.py                     # MAS orchestrator (Genie, UC Functions, Knowledge Assistant)

# Testing
tests/test_production_readiness.py    # Automated test suite
test_pa_tools.py                      # PA tools validation
docs/TESTING.md                       # Testing guide

# Documentation
docs/QUICK_START_COMMANDS.md          # This guide!
docs/PA_DEMO_EXAMPLES.md              # Demo scenarios
docs/PA_QUICK_REFERENCE.md            # Quick reference
docs/PRIOR_AUTH_DEMO_GUIDE.md         # Complete demo guide
docs/MAS_INTEGRATION_PLAN.md          # MAS architecture guide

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
python tests/test_production_readiness.py
# Output: "🎉 ALL TESTS PASSED - PRODUCTION READY!"

# 2. MAS endpoint is healthy
python -c "from mcp_mas_client import get_mas_client; print(get_mas_client().get_health_status())"
# Output: "healthy"

# 3. App is accessible
curl -s http://localhost:8501/_stcore/health
# Output: "ok"

# 4. Functions exist
databricks sql -c "SHOW USER FUNCTIONS IN rtpa_catalog.payor_pa" | wc -l
# Output: 8 or more

# 5. Data exists
databricks sql -c "SELECT COUNT(*) FROM rtpa_catalog.payor_pa.prior_authorizations"
# Output: 50 or more
```

---

**Last Updated:** October 17, 2025  
**Total Setup Time:** 15-20 minutes  
**Tests Passing:** 9/9 (100%) ✅

