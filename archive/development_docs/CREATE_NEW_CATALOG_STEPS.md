# Steps to Create New Catalog for RTPA

## 🎯 Goal
Create a fresh catalog with clean MCP server access for Prior Authorization functions.

---

## 📝 Steps to Execute in Databricks

### **Step 1: Create New Catalog**

```sql
-- In Databricks SQL Editor or Notebook
CREATE CATALOG IF NOT EXISTS rtpa_catalog
COMMENT 'Prior Authorization system catalog with MCP support';

-- Verify
SHOW CATALOGS LIKE 'rtpa_catalog';
```

### **Step 2: Create Schema**

```sql
USE CATALOG rtpa_catalog;

CREATE SCHEMA IF NOT EXISTS payor_pa
COMMENT 'Prior Authorization operations schema';

-- Verify
SHOW SCHEMAS IN rtpa_catalog;
```

### **Step 3: Create Functions (Copy from existing)**

```sql
USE CATALOG rtpa_catalog;
USE SCHEMA payor_pa;

-- Option A: Recreate functions manually
-- Copy the CREATE FUNCTION statements from your notebook

-- Option B: Copy from existing schema (if possible)
-- Check Databricks docs for CLONE SCHEMA functionality
```

### **Step 4: Test MCP Access**

Run from your local machine:

```bash
cd /Users/vik.malhotra/hospital_ai_system
conda run -n azure_databricks_py311 python test_new_catalog.py rtpa_catalog payor_pa
```

---

## 🔧 Quick Test Commands

### **After creating catalog/schema:**

```bash
# Test 1: Check if schema exists and has functions
python test_new_catalog.py rtpa_catalog payor_pa

# Test 2: Update config and restart app
# Edit config.py:
#   CATALOG_NAME = "rtpa_catalog"
#   SCHEMA_NAME = "payor_pa"

# Restart app
./start_mcp_app.sh
```

---

## 📊 Expected Results

### **If MCP Works:**
```
✅ Schema exists
✅ Functions found
✅ MCP client created successfully!
✅ MCP server responding!
```

### **If MCP Still Doesn't Work:**
```
✅ Schema exists
✅ Functions found
✅ MCP client created
⚠️  MCP server not responding yet
```

This would confirm it's a Databricks workspace-level MCP configuration issue.

---

## 🎯 Alternative Approach

If creating a new catalog doesn't work, we have confirmed the issue is:

**Databricks MCP server availability is workspace/environment specific**

Solutions:
1. Contact Databricks support to enable MCP for UC Functions
2. Use SQL Warehouse for function execution
3. Deploy to Databricks Apps (where MCP is fully supported)

---

## 📝 Notes

- MCP for UC Functions may be in preview/beta
- May require specific workspace settings
- May need admin privileges to enable
- Check Databricks documentation for latest MCP requirements




