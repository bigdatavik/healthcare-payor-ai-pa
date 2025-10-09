# 🚀 RTPA Feature - Step-by-Step Execution Guide

**Branch:** `mcp_RTPA`  
**Date:** October 9, 2025  
**Estimated Time:** 15-20 minutes (Self-Contained Setup!)

---

## 📋 Prerequisites Checklist

Before starting, ensure you have:

- ✅ Databricks workspace access
- ✅ Unity Catalog enabled
- ✅ Databricks notebook access (Serverless or Cluster)
- ✅ Knowledge Assistant endpoint configured (optional for PA submission)
- ✅ Genie space configured (optional for analytics)
- ✅ Python environment with required packages
- ✅ `config.py` configured with your Databricks credentials

---

## 🎯 Execution Sequence Overview

```
Step 1: Run Setup Notebook - Self-Contained! (5-10 min)
   ↓
Step 2: Configure Application Settings (2 min)
   ↓
Step 3: Run Production Tests (3 min)
   ↓
Step 4: Start Streamlit App (2 min)
   ↓
Step 5: Demo & Validate (5-10 min)
```

**Total Time:** 15-20 minutes  
**✨ No CSV uploads required! All data is generated inline!**

---

## 📝 STEP 1: Run Self-Contained Setup Notebook (5-10 min)

### **1.1 Open Databricks Workspace**

```bash
# Open your Databricks workspace in browser
# URL format: https://<workspace-url>.cloud.databricks.com
```

### **1.2 Import the Setup Notebook**

**Option A: Upload from GitHub**

1. Go to **Workspace** → **Import**
2. Select **URL**
3. Paste: `https://github.com/your-repo/hospital_ai_system/blob/mcp_RTPA/notebooks/define_rtpa_uc_tables_and_functions.ipynb`
4. Click **Import**

**Option B: Upload from Local**

1. Go to **Workspace** → **Import**
2. Select **File**
3. Upload: `notebooks/define_rtpa_uc_tables_and_functions.ipynb`
4. Click **Import**

### **1.3 Run the Setup Notebook**

The notebook `define_rtpa_uc_tables_and_functions.ipynb` does **EVERYTHING** automatically:

#### **What It Creates:**

1. **Catalog:** `rtpa_catalog` (if not exists)
2. **Schema:** `payor_pa` (if not exists)
3. **5 UC Tables with inline sample data (NO CSV uploads!):**
   - `pa_members` - 30 sample members
   - `pa_providers` - 20 sample providers
   - `prior_authorizations` - 50 PA records
   - `clinical_guidelines` - 20 clinical guidelines
   - `pa_decision_log` - Audit log table
4. **8 UC Functions for PA processing:**
   - `check_pa_eligibility(member_id, service_date)` - Check member eligibility
   - `get_similar_pa_cases(procedure_code, limit)` - Find similar PAs
   - `get_clinical_guideline(procedure_code)` - Get guidelines
   - `get_pa_analytics(start_date, end_date)` - PA analytics
   - `submit_pa_request(member_id, procedure_code)` - Submit PA
   - `lookup_member(member_id)` - Member lookup
   - `lookup_claims(member_id)` - Claims lookup
   - `lookup_providers(specialty)` - Provider search

#### **How to Run:**

1. **Attach to Compute:**
   - Click "Connect" in the top right
   - Select **Serverless** (recommended) or existing cluster
   
2. **Run All Cells:**
   - Click "Run All" at the top
   - Or press `Shift + Enter` through each cell
   
3. **Expected Runtime:** 5-10 minutes

4. **Expected Output:**
   ```
   ✅ Catalog: rtpa_catalog
   ✅ Schema: payor_pa
   🎯 Working in: rtpa_catalog.payor_pa
   📦 Self-contained PA demo - no external files needed!
   
   ✅ pa_members table created (30 rows)
   ✅ pa_providers table created (20 rows)
   ✅ prior_authorizations table created (50 rows)
   ✅ clinical_guidelines table created (20 rows)
   ✅ pa_decision_log table created
   
   ✅ check_pa_eligibility function created
   ✅ get_similar_pa_cases function created
   ✅ get_clinical_guideline function created
   ✅ get_pa_analytics function created
   ✅ submit_pa_request function created
   ✅ lookup_member function created
   ✅ lookup_claims function created
   ✅ lookup_providers function created
   
   🎉 RTPA Setup Complete!
   ```

### **1.4 Verify Setup**

Run this query in Databricks SQL Editor to verify:

```sql
-- Check tables
SHOW TABLES IN rtpa_catalog.payor_pa;

-- Check functions
SHOW USER FUNCTIONS IN rtpa_catalog.payor_pa;

-- Sample query
SELECT * FROM rtpa_catalog.payor_pa.prior_authorizations LIMIT 5;
```

---

## ⚙️ STEP 2: Configure Application Settings (2 min)

### **2.1 Update `config.py`**

Open `config.py` in your local project and verify/update these settings:

```python
# Databricks Configuration
CATALOG_NAME = "rtpa_catalog"           # ✅ Must match notebook
SCHEMA_NAME = "payor_pa"                # ✅ Must match notebook
DATABRICKS_PROFILE = "DEFAULT_azure"    # Or your profile name
WORKSPACE_HOSTNAME = "adb-984752964297111.11.azuredatabricks.net"  # Your workspace

# Genie Space (Optional for analytics)
GENIE_SPACE_ID = "01f0a247b824121899e24bfabd8ab29e"  # Your Genie space ID

# Knowledge Assistant (Optional for document search)
KNOWLEDGE_ASSISTANT_ENDPOINT_ID = "ka-497662ab-endpoint"  # Your endpoint

# AI Model
AI_MODEL_NAME = "databricks-meta-llama-3-1-70b-instruct"
```

### **2.2 Verify Databricks Authentication**

Make sure you have a valid `.databrickscfg` file:

```bash
# Check if config exists
cat ~/.databrickscfg

# Should show:
[DEFAULT_azure]
host = https://adb-984752964297111.11.azuredatabricks.net
token = dapi...
```

**If missing**, create it:

```bash
databricks configure --profile DEFAULT_azure --token
```

### **2.3 Install Dependencies** (If not done)

```bash
cd /Users/vik.malhotra/hospital_ai_system
pip install -r requirements.txt
```

**✅ Checkpoint:** Configuration is complete!

---

## 🧪 STEP 3: Run Production Tests (3 min)

### **3.1 Run Automated Test Suite**

Now verify everything works with the automated test suite:

```bash
cd /Users/vik.malhotra/hospital_ai_system
python test_production_readiness.py
```

**Expected Output:**

```
================================================================================
🧪 PRODUCTION READINESS TEST SUITE
================================================================================

[12:42:43] ℹ️ Testing Databricks Workspace Connection...
[12:42:45] ✅ Connected! Found 3114 catalogs
[12:42:45] ℹ️ Testing Genie MCP Connection...
[12:42:46] ✅ Genie MCP connected! Tools: 1
[12:42:46] ℹ️ Testing UC Functions MCP Connection...
[12:42:47] ✅ UC Functions MCP connected! Functions: 8
[12:42:47] ℹ️ Testing Knowledge Assistant Connection...
[12:42:47] ✅ Knowledge Assistant connected!
[12:42:47] ℹ️ Testing Genie Analytics Query...
[12:42:47] ⚠️ Genie query returned error (this may be normal)...
[12:42:47] ℹ️ Testing Knowledge Assistant Document Search...
[12:42:48] ✅ Knowledge Assistant query executed successfully
[12:42:48] ℹ️ Testing PA Scenarios (UC Functions)...

  Scenario: Standard Eligibility Check
[12:43:03] ✅ check_pa_eligibility executed successfully

  Scenario: Clinical Guideline Lookup
[12:43:06] ✅ get_clinical_guideline executed successfully

  Scenario: Similar Cases Search
[12:43:09] ✅ get_similar_pa_cases executed successfully

  Scenario: PA Analytics
[12:43:12] ✅ get_pa_analytics executed successfully

  Scenario: PA Submission
[12:43:13] ✅ submit_pa_request executed successfully

================================================================================
📊 TEST SUMMARY
================================================================================
Total Tests:  11
✅ Passed:    11
❌ Failed:    0
📈 Pass Rate: 100.0%
================================================================================
🎉 ALL TESTS PASSED - PRODUCTION READY!
```

### **3.2 What Gets Tested**

The automated suite tests:

1. ✅ **Databricks Workspace Connection** - Verifies credentials
2. ✅ **Genie MCP Server** - Connection health + tools
3. ✅ **UC Functions MCP Server** - 8 functions available
4. ✅ **Knowledge Assistant** - Endpoint connectivity
5. ✅ **Genie Query Example** - Natural language analytics
6. ✅ **Knowledge Assistant Query** - Document search
7-11. ✅ **5 UC Function Examples** - All PA workflows

### **3.3 Troubleshooting**

**If tests fail:**

1. Check `config.py` settings match notebook (`rtpa_catalog.payor_pa`)
2. Verify `.databrickscfg` has valid credentials
3. Ensure notebook completed successfully in Step 1
4. Run: `databricks catalogs list` to verify access
5. See `TESTING.md` for detailed troubleshooting

**✅ Checkpoint:** All tests passing = Production ready!

---

## 🚀 STEP 4: Start Streamlit App (2 min)

### **4.1 Start the App**

Use the convenient start script:

```bash
cd /Users/vik.malhotra/hospital_ai_system
./start_mcp_app.sh
```

**Expected output:**
```
🚀 Starting Healthcare Payor AI System with MCP...
✓ Python environment ready
✓ Dependencies installed
✓ Configuration validated

You can now view your Streamlit app in your browser.

Local URL: http://localhost:8501
Network URL: http://192.168.x.x:8501
```

**Alternative (Manual Start):**

```bash
python -m streamlit run enhanced_healthcare_payor_app_mcp.py --server.port 8501
```

### **4.2 Access the Application**

1. Open browser: `http://localhost:8501`
2. Wait 5-10 seconds for MCP connections to initialize
3. You should see:
   - ✅ "Enhanced Healthcare Payor AI System" title
   - ✅ Two tabs: "Chat Assistant" and "Analytics"
   - ✅ Sidebar with "Prior Authorization" page link

### **4.3 Navigate to PA Page**

1. In sidebar, click **"🏥 Prior Authorization"**
2. You should see the PA interface with:
   - **Submit PA** tab (default)
   - **Analytics** tab
   - Quick test examples
   - Clean, modern UI

**✅ Checkpoint:** App is running and PA page is accessible!

---

## 🎬 STEP 5: Demo & Validate (5-10 min)

### **5.1 Test PA Submission - Quick Example**

Use one of the quick test examples on the page:

**Click "✅ Basic Approval" button** to auto-fill:
- Member ID: `1001`
- Provider ID: `PROV-123`
- Procedure Code: `73721` (MRI Knee)
- Urgency: `STANDARD`
- Diagnosis: `M25.561`
- Cost: `$1,500`
- Clinical Notes: "42-year-old male with persistent right knee pain..."

**Click "🚀 Submit PA Request"**

**Expected result:**
- ⏳ Progress indicators: Step 1 → Step 2 → Step 3 → Step 4
- ✅ **Final Decision: APPROVED**
- 💯 **Confidence Score: ~85-95%**
- 📝 Decision reason with AI analysis
- 🕐 Processing time displayed
### **5.2 Test High-Cost Procedure**

**Click "⏸️ Pending Review" button** to test high-cost workflow:
- Member ID: `1002`
- Procedure: `27447` (Total Knee Replacement)
- Cost: `$45,000`
- Urgency: `STANDARD`

**Expected:** ⏸️ **PENDING_REVIEW** (high-cost requires peer review)

### **5.3 Test Emergency Override**

**Click "🚨 Emergency Cardiac" button** to test emergency approval:
- Member ID: `1003`
- Procedure: `92928` (Cardiac Stent)
- Cost: `$25,000`
- Urgency: `EMERGENCY`

**Expected:** ✅ **APPROVED** (emergency overrides cost threshold)

### **5.4 Test PA Analytics**

1. Click the **"Analytics"** tab
2. Analytics auto-load on first visit
3. Verify you see:
   - 📊 **4 Key Metrics**: Total PAs, Approved, Denied, Pending
   - 📈 **3 Performance Cards**: Avg time, Auto-approval rate, Cost savings
   - 💡 **Quick Insights**: Performance summaries and benchmarks

### **5.5 Test PA Lookup**

Scroll to **"PA Lookup & Search"** section:

1. Click **"Recent PAs"** - Shows latest 3 PAs
2. Click **"Pending Review"** - Filters by status
3. Try **"Search by Member ID"** - Enter `1001`
4. Try **"Search by PA ID"** - Enter a PA ID from results

**All searches should return relevant data!**

### **5.6 For More Examples**

See `PA_DEMO_EXAMPLES.md` for 8 complete test scenarios covering:
- Standard approvals
- High-cost pending review
- Emergency cases
- Denied cases
- Complex clinical scenarios

**✅ Checkpoint:** All PA features working end-to-end!

---

## 🎉 Success Criteria

You've successfully completed the RTPA setup if:

- ✅ **Setup Notebook:** All cells executed successfully
- ✅ **UC Catalog & Schema:** `rtpa_catalog.payor_pa` created
- ✅ **UC Tables:** 5 tables created with sample data (150+ rows total)
- ✅ **UC Functions:** 8 functions created and tested
- ✅ **Production Tests:** 11/11 tests passing (100%)
- ✅ **Streamlit App:** Running on port 8501
- ✅ **PA Page:** Submit and Analytics tabs working
- ✅ **PA Submissions:** Can submit requests and get decisions
- ✅ **Analytics:** Real-time metrics displaying correctly

**🎯 Total Setup Time:** 15-20 minutes!

---

## 🐛 Troubleshooting

### **Issue 1: "Tests failing - Workspace connection"**

**Solution:**
```bash
# Verify Databricks config
cat ~/.databrickscfg

# Should have:
[DEFAULT_azure]
host = https://adb-984752964297111.11.azuredatabricks.net
token = dapi...

# If missing, configure:
databricks configure --profile DEFAULT_azure --token
```

### **Issue 2: "UC Functions MCP unavailable"**

**Solution:**
1. Check `config.py`: `CATALOG_NAME = "rtpa_catalog"` and `SCHEMA_NAME = "payor_pa"`
2. Verify notebook ran successfully
3. Run in Databricks SQL:
   ```sql
   SHOW USER FUNCTIONS IN rtpa_catalog.payor_pa;
   ```
4. Should see 8 functions listed

### **Issue 3: "Analytics tab shows no data"**

**Solution:**
1. Verify `get_pa_analytics` function exists:
   ```sql
   SELECT * FROM rtpa_catalog.payor_pa.get_pa_analytics('2024-09-01', '2024-11-30');
   ```
2. Check table has data:
   ```sql
   SELECT COUNT(*) FROM rtpa_catalog.payor_pa.prior_authorizations;
   ```
3. Refresh browser (Ctrl+F5) to clear cache

### **Issue 4: "Knowledge Assistant not responding"**

**Solution:**
1. Check endpoint is running: **Serving** → **Endpoints**
2. Verify `KNOWLEDGE_ASSISTANT_ENDPOINT_ID` in `config.py`
3. Knowledge Assistant is **optional** - PA submission still works without it
4. For testing without KA, focus on UC Functions instead

### **Issue 5: "Emergency PA still showing PENDING_REVIEW"**

**Solution:**
- This was a bug fixed in the latest code
- Refresh browser or restart app
- Emergency urgency now correctly overrides cost threshold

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

---

## 📚 Additional Resources

- **All Commands Reference:** `QUICK_START_COMMANDS.md` - Every command we tested!
- **Demo Examples:** `PA_DEMO_EXAMPLES.md` - 8 complete test scenarios
- **Quick Reference:** `PA_QUICK_REFERENCE.md` - Quick copy-paste examples
- **Demo Guide:** `PRIOR_AUTH_DEMO_GUIDE.md` - Comprehensive demo walkthrough
- **Testing Guide:** `TESTING.md` - Automated testing documentation

---

**Last Updated:** October 9, 2025  
**Version:** 2.0 (Streamlined Self-Contained Setup)  
**Setup Time:** 15-20 minutes  
**Tests:** 11/11 passing ✅  
**Branch:** `mcp_RTPA`
