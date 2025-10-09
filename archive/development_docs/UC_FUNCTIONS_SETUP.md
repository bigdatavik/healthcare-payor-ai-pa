# 🔧 UC Functions Setup Required

## ❌ Current Issue

UC Functions are **not executing** because they require one of:

1. ✅ **MCP Server** (preferred) - Currently unavailable
2. ❌ **SQL Warehouse** - Not configured  
3. ❌ **Serverless Compute** - Not configured

## ✅ Quick Fix Options

### **Option 1: Enable in Main Chat Interface (Works Now!)**

The **Chat Assistant** page (main interface) uses the UC Functions through the LangChain agent, which should work even with MCP fallback.

**Test it:**
1. Go to main Chat Assistant page
2. Try: `"Check eligibility for member 1001"`
3. The AI agent will route to UC Functions

### **Option 2: Add SQL Warehouse ID to Config**

1. **Get your SQL Warehouse ID:**
   ```sql
   -- In Databricks SQL:
   SELECT current_warehouse()
   ```
   
2. **Add to `config.py`:**
   ```python
   SQL_WAREHOUSE_ID = "your_warehouse_id_here"
   ```

3. **Update UC Functions client** to use warehouse for execution

### **Option 3: Use Serverless (Recommended for Production)**

In Databricks, enable Serverless SQL:
- Go to SQL → Warehouses
- Create Serverless warehouse
- Use that ID in config

## 📊 **What's Working vs Not Working**

| Component | Status | Why |
|-----------|--------|-----|
| **UC Functions Created** | ✅ Working | 5 functions exist in `my_catalog.payor_pa` |
| **MCP Server Endpoint** | ⚠️ Unavailable | Managed MCP may not be enabled |
| **Direct SQL Execution** | ❌ Not Working | No SQL Warehouse configured |
| **Main Chat Interface** | ✅ Should Work | Uses LangChain routing |
| **PA Page Direct Calls** | ❌ Not Working | Needs warehouse or MCP |

## 🎯 **Recommended Path Forward**

**For immediate testing:**
1. Use the **main Chat Assistant interface**
2. Test queries like:
   - "Check eligibility for member 1001"
   - "Get clinical guidelines for procedure 73721"
   - "Show me similar PA cases"

**For PA page integration:**
1. Add SQL Warehouse ID to config
2. Update UC Functions client to execute via warehouse
3. Test PA submission with real function calls

## 📝 **Test Commands**

```bash
# Test if functions are accessible
python test_uc_functions.py

# Result: ✅ 5 functions found (but can't execute without warehouse)
```

## 🔗 **Related Files**

- `mcp_uc_functions_client.py` - Client that needs warehouse ID
- `pages/03_🏥_Prior_Authorization.py` - PA page trying to call functions  
- `enhanced_healthcare_payor_app_mcp.py` - Main chat (should work)
- `config.py` - Needs SQL_WAREHOUSE_ID added

---

**Status:** Functions exist but need execution environment configured
**Next Step:** Test main Chat Assistant or add SQL Warehouse ID


