# 🔮 Configuring Genie for RTPA Tables

**Problem:** Your existing Genie space (`01f06a3068a81406a386e8eaefc74545`) is configured for `payor_gold` schema, but RTPA tables are in `payor_pa` schema.

**Solution:** Add the `payor_pa` schema to your existing Genie space OR create a new Genie space for RTPA.

---

## ✅ **Option 1: Add RTPA Schema to Existing Genie Space** (RECOMMENDED)

This allows **one Genie space** to query **both** `payor_gold` AND `payor_pa` tables.

### **Steps:**

1. **Open Databricks Workspace**
   - Navigate to: **AI & ML** → **Genie**
   - Find your Genie space: `01f06a3068a81406a386e8eaefc74545`

2. **Edit Genie Space Configuration**
   - Click **Settings** (gear icon)
   - Go to **Data Sources** or **Schema Access**

3. **Add New Schema**
   - Click **+ Add Schema** or **Add Data Source**
   - Select: `my_catalog.payor_pa`
   - Click **Save**

4. **Sync/Index the Schema**
   - Genie will automatically index the new tables
   - Wait 1-2 minutes for indexing to complete

5. **Verify Access**
   - Test query in Genie: "Show me tables in payor_pa schema"
   - Test query: "How many rows are in prior_authorizations table?"

### **Benefits:**
- ✅ Single Genie space for all queries
- ✅ Can join data across `payor_gold` and `payor_pa`
- ✅ No code changes needed
- ✅ Unified analytics experience

### **Example Cross-Schema Queries:**
```
"Show me members from payor_gold who have PAs in payor_pa"
"Compare claims data from payor_gold with PA decisions from payor_pa"
"Which high-cost members from payor_gold have the most denied PAs?"
```

---

## 🆕 **Option 2: Create a Dedicated RTPA Genie Space**

Create a **new Genie space** specifically for RTPA analytics.

### **Steps:**

1. **Create New Genie Space**
   - Go to: **AI & ML** → **Genie**
   - Click **Create Genie Space**
   - Name: `Healthcare Payor - Prior Authorization`
   - Description: `Real-time prior authorization analytics and insights`

2. **Configure Data Access**
   - Add schema: `my_catalog.payor_pa`
   - Select all RTPA tables:
     - `prior_authorizations`
     - `clinical_guidelines`
     - `pa_decision_log`
     - `pa_analytics_summary`
     - `pa_members`
     - `pa_providers`

3. **Save and Index**
   - Click **Create**
   - Wait for indexing to complete

4. **Get the New Genie Space ID**
   - Copy the Genie Space ID (format: `01f...`)
   - You'll need this for configuration

5. **Update config.py** (Optional)
   ```python
   # Add new configuration for RTPA Genie space
   GENIE_SPACE_ID_RTPA = "your-new-genie-space-id"  # New RTPA-specific Genie space
   GENIE_SPACE_ID = "01f06a3068a81406a386e8eaefc74545"  # Original payor_gold Genie space
   ```

### **Benefits:**
- ✅ Focused RTPA analytics
- ✅ Cleaner query experience (no unrelated tables)
- ✅ Separate permissions if needed
- ✅ Optimized for PA use cases

### **Drawbacks:**
- ❌ Cannot join with `payor_gold` data
- ❌ Need to manage two Genie spaces
- ❌ May need code changes to route queries

---

## 🔄 **Option 3: Use Both Genie Spaces (Advanced)**

Use **both** Genie spaces and route queries based on context.

### **Implementation:**

```python
# In config.py
GENIE_SPACE_ID_GENERAL = "01f06a3068a81406a386e8eaefc74545"  # payor_gold
GENIE_SPACE_ID_RTPA = "your-new-rtpa-genie-space-id"  # payor_pa

# In enhanced_healthcare_payor_app_mcp.py
def get_appropriate_genie_space(query: str) -> str:
    """Route query to appropriate Genie space based on context"""
    rtpa_keywords = ['prior authorization', 'pa', 'approval', 'clinical guideline']
    
    if any(keyword in query.lower() for keyword in rtpa_keywords):
        return GENIE_SPACE_ID_RTPA
    else:
        return GENIE_SPACE_ID_GENERAL
```

### **Benefits:**
- ✅ Best of both worlds
- ✅ Optimized for each use case
- ✅ Flexible routing

### **Drawbacks:**
- ❌ More complex configuration
- ❌ Requires code changes
- ❌ User needs to know which space to use

---

## 🎯 **Recommendation: Option 1**

**Add `payor_pa` schema to your existing Genie space** because:

1. ✅ **Simplest** - No code changes needed
2. ✅ **Most Powerful** - Can query across all schemas
3. ✅ **Better UX** - Single interface for all queries
4. ✅ **Cross-Schema Joins** - Can correlate PA data with claims/member data

---

## 📋 **What Queries Will Work After Configuration**

### **RTPA-Specific Queries:**
```
"How many PAs were submitted this month?"
"What's the approval rate for MRI procedures?"
"Show me denied PAs with reasons"
"Which providers have the most PA requests?"
```

### **Cross-Schema Queries (Only with Option 1):**
```
"Show me high-cost members from payor_gold who have pending PAs"
"Compare PA approval rates with claims costs"
"Which members with chronic conditions have the most PAs?"
"Correlate PA denials with subsequent ER visits"
```

### **General Queries (Still Work):**
```
"Show me top 10 members by total claims"
"What's the average claim amount by provider?"
"Member enrollment trends over time"
```

---

## 🚀 **Quick Start: Add Schema to Existing Genie**

### **5-Minute Setup:**

1. **Open Genie Space**
   ```
   URL: https://adb-984752964297111.11.azuredatabricks.net/genie/01f06a3068a81406a386e8eaefc74545
   ```

2. **Add Schema**
   - Settings → Data Sources → Add Schema
   - Select: `my_catalog.payor_pa`
   - Save

3. **Test Query**
   ```
   "Show me all tables in payor_pa schema"
   ```

4. **Verify RTPA Tables**
   ```
   "How many rows are in prior_authorizations?"
   ```

5. **Done!** ✅

---

## 🔧 **Troubleshooting**

### **Issue: Genie can't see payor_pa tables**

**Solution:**
- Verify Unity Catalog permissions
- Ensure Genie has SELECT permission on `my_catalog.payor_pa.*`
- Re-sync the Genie space

### **Issue: Queries are slow**

**Solution:**
- Check table statistics: `ANALYZE TABLE my_catalog.payor_pa.prior_authorizations COMPUTE STATISTICS`
- Ensure tables are properly partitioned
- Consider creating indexes

### **Issue: Cross-schema joins fail**

**Solution:**
- Verify both schemas are added to Genie space
- Check permissions on both schemas
- Try simpler queries first

---

## 📊 **Expected Genie Performance**

| Query Type | Response Time | Accuracy |
|------------|---------------|----------|
| Simple counts | 1-2 seconds | 99%+ |
| Aggregations | 2-5 seconds | 95%+ |
| Joins (2 tables) | 3-7 seconds | 90%+ |
| Complex analytics | 5-15 seconds | 85%+ |
| Cross-schema joins | 5-20 seconds | 80%+ |

---

## 💡 **Pro Tips**

1. **Use Specific Table Names**
   - ✅ "Show me data from prior_authorizations table"
   - ❌ "Show me PA data" (ambiguous)

2. **Be Explicit About Schema**
   - ✅ "Query the payor_pa.prior_authorizations table"
   - ❌ "Query the PA table" (unclear)

3. **Start Simple**
   - Test basic queries first
   - Build up to complex analytics
   - Verify results before trusting

4. **Use Date Filters**
   - ✅ "PAs from last 30 days"
   - ❌ "All PAs" (may be slow on large datasets)

---

## 📚 **Next Steps**

### **After Configuration:**

1. ✅ Test 5-10 sample queries
2. ✅ Document common queries for your team
3. ✅ Add "Ask Genie" section to RTPA UI
4. ✅ Train users on effective query patterns
5. ✅ Monitor Genie usage and performance

---

**Last Updated:** October 5, 2025  
**Configuration:** Genie Space `01f06a3068a81406a386e8eaefc74545`  
**Target Schema:** `my_catalog.payor_pa`
