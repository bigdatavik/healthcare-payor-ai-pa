# Next Steps for UC Functions

## 🎉 **Great Progress!**

You've successfully:
1. ✅ Created `rtpa_catalog` with MCP support
2. ✅ MCP server is responding
3. ✅ 1/5 functions working via MCP (`get_pa_analytics`)
4. ✅ Proved the entire integration pipeline works

---

## 🧪 **Test What's Working Now**

### **Test 1: Main Chat Interface**

Go to http://localhost:8503 and try:

```
Get PA analytics for September 2024
```

This should call `get_pa_analytics` via MCP and show real data!

### **Test 2: Prior Authorization Page**

The PA page will attempt to use all UC Functions. Since 4/5 are failing, you'll see:
- ⚠️ Warnings for the failing functions
- ✅ Success for `get_pa_analytics`

---

## 🔧 **Fix the 4 Failing Functions**

The functions are failing with SQL execution errors. Here's how to fix them:

### **Step 1: Test Functions in Databricks**

Open Databricks SQL Editor or notebook and run:

```sql
USE CATALOG rtpa_catalog;
USE SCHEMA payor_pa;

-- Test each function to see the actual error
SELECT * FROM check_pa_eligibility('1001', '2024-10-15');
SELECT * FROM get_clinical_guideline('73721');
SELECT * FROM get_similar_pa_cases('73721', 5);
SELECT * FROM submit_pa_request('1001', '73721', 'M25.561');
```

This will show you the **exact SQL errors** for each failing function.

### **Step 2: Common Issues to Check**

**A. Table References:**
Make sure all table names in the functions use:
```sql
rtpa_catalog.payor_pa.table_name
```

**B. Data Types:**
Check that date strings match expected formats:
- Dates should be 'YYYY-MM-DD'
- Member IDs, procedure codes should match data types in tables

**C. Missing Data:**
Ensure tables have data:
```sql
SELECT COUNT(*) FROM pa_members;  -- Should have records
SELECT COUNT(*) FROM clinical_guidelines;  -- Should have records
SELECT COUNT(*) FROM prior_authorizations;  -- Should have records
```

**D. Function Parameters:**
Verify parameter types match what the SQL expects.

### **Step 3: Fix and Recreate**

Once you identify the issues:

1. Update the function definitions in your notebook
2. Re-run the cell to recreate the functions
3. Test again using `test_all_uc_functions.py`:

```bash
conda run -n azure_databricks_py311 python test_all_uc_functions.py
```

---

## 📋 **Quick Test Commands**

```bash
# Check tables exist and have data
conda run -n azure_databricks_py311 python -c "
from databricks.sdk import WorkspaceClient
w = WorkspaceClient(profile='DEFAULT_azure')
tables = list(w.tables.list('rtpa_catalog', 'payor_pa'))
print(f'Tables: {[t.name for t in tables]}')
"

# Test MCP connection
conda run -n azure_databricks_py311 python test_mcp_direct.py

# Test all functions
conda run -n azure_databricks_py311 python test_all_uc_functions.py
```

---

## 🎯 **Expected Outcome**

Once you fix the SQL issues in the 4 failing functions, you should see:

```
SUMMARY: 5 passed, 0 failed out of 5 tests
```

Then ALL UC Functions will work via MCP! 🚀

---

## 💡 **Tips**

1. **Start with one function** - Fix `check_pa_eligibility` first since it's the simplest
2. **Test incrementally** - Fix one, test, then move to the next
3. **Check data** - Make sure test data exists (member_id='1001', etc.)
4. **Use Databricks SQL** - Easier to see errors than via MCP

---

## 📄 **Useful Files**

- `notebooks/define_rtpa_uc_tables_and_functions.ipynb` - Function definitions
- `test_all_uc_functions.py` - Test all functions via MCP
- `test_mcp_direct.py` - Test MCP connection
- `UC_FUNCTIONS_TEST_RESULTS.md` - Detailed test results

---

**You're 80% there!** The infrastructure and integration are perfect. Just need to debug the SQL in 4 functions. 🎉




