# 🔮 Genie Use Cases for RTPA Feature

**Purpose:** This document outlines how to leverage Genie for advanced Prior Authorization analytics and insights.

**Integration:** Genie can query all Unity Catalog tables, including the new RTPA tables in `my_catalog.payor_pa` schema.

---

## 📊 **What Genie Can Do for RTPA**

### **1. Advanced Analytics Queries** 📈

Genie excels at **natural language queries** that require complex SQL across multiple tables:

#### **Trend Analysis:**
```
User: "Show me PA approval trends over the last 6 months by procedure type"
Genie: Queries prior_authorizations table, groups by month and procedure_code, calculates approval rates
```

#### **Comparative Analysis:**
```
User: "Compare PA decision times between emergency and standard requests"
Genie: Analyzes decision_time_seconds grouped by urgency level
```

#### **Provider Performance:**
```
User: "Which providers have the highest PA approval rates?"
Genie: Joins prior_authorizations with pa_providers, calculates approval rates per provider
```

#### **Cost Analysis:**
```
User: "What's the total cost savings from auto-approved PAs vs manual review?"
Genie: Calculates cost difference based on decision types and volumes
```

---

### **2. Real-Time Decision Support** 🤖

Genie can provide **contextual insights** during PA submission:

#### **Similar Case Analysis:**
```
User: "How many MRI knee PAs were approved in the last month?"
Genie: Queries prior_authorizations for procedure_code='73721', status='APPROVED'
```

#### **Guideline Compliance:**
```
User: "What percentage of cardiac PAs meet auto-approval criteria?"
Genie: Joins prior_authorizations with clinical_guidelines, calculates compliance rate
```

#### **Member History:**
```
User: "Show all prior PAs for member 1001"
Genie: Queries prior_authorizations filtered by member_id
```

---

### **3. Operational Monitoring** 🔍

Genie can answer **operational questions** in real-time:

#### **Volume Tracking:**
```
User: "How many PAs were submitted today?"
Genie: Counts prior_authorizations where requested_date = today
```

#### **Bottleneck Detection:**
```
User: "Which procedure codes have the longest average decision times?"
Genie: Groups by procedure_code, calculates avg(decision_time_seconds)
```

#### **Denial Analysis:**
```
User: "What are the top 3 reasons for PA denials this month?"
Genie: Groups by decision_reason where decision='DENY', counts occurrences
```

---

### **4. Compliance & Audit** 📋

Genie can support **compliance reporting**:

#### **Audit Trail:**
```
User: "Show all PA decisions made by the AI agent in the last week"
Genie: Queries pa_decision_log with date filters
```

#### **Guideline Adherence:**
```
User: "Are we following clinical guidelines for orthopedic procedures?"
Genie: Joins prior_authorizations with clinical_guidelines, checks compliance
```

#### **Turnaround Time Compliance:**
```
User: "What percentage of urgent PAs were decided within 24 hours?"
Genie: Filters by urgency='EMERGENCY', calculates percentage meeting SLA
```

---

### **5. Predictive Insights** 🔮

Genie can identify **patterns and predictions**:

#### **Approval Prediction:**
```
User: "What factors predict PA approval for cardiac procedures?"
Genie: Analyzes correlations between clinical_notes, diagnosis_codes, and decisions
```

#### **Volume Forecasting:**
```
User: "Based on trends, how many PAs should we expect next month?"
Genie: Analyzes historical volume trends, provides forecast
```

#### **Risk Identification:**
```
User: "Which members have multiple denied PAs?"
Genie: Groups by member_id where decision='DENY', counts occurrences
```

---

## 🎯 **How to Use Genie in the RTPA App**

### **Option 1: Chat Interface (Current)**

Users can ask Genie questions directly in the main chat:

```python
# In enhanced_healthcare_payor_app_mcp.py
# User types: "Show me PA approval rates by procedure type"
# Agent routes to Genie tool automatically
```

**Example Questions:**
- "What's our PA approval rate this month?"
- "Show me the top 10 most common PA procedures"
- "How many emergency PAs were submitted today?"
- "What's the average decision time for MRI requests?"

---

### **Option 2: Analytics Tab Enhancement (Recommended)**

Add a **"Ask Genie"** section to the PA Analytics tab:

```python
# In pages/03_🏥_Prior_Authorization.py - Tab 2 (PA Analytics)

with tab2:
    st.header("📊 PA Analytics Dashboard")
    
    # Existing metrics...
    
    # NEW: Genie Query Section
    st.markdown("---")
    st.subheader("🔮 Ask Genie About PA Data")
    
    genie_query = st.text_input(
        "Ask a question about PA data:",
        placeholder="e.g., 'What's the approval rate for MRI procedures?'"
    )
    
    if st.button("Ask Genie"):
        with st.spinner("Genie is analyzing..."):
            # Call Genie MCP client
            from mcp_genie_client import get_genie_mcp_client
            genie_client = get_genie_mcp_client()
            result = genie_client.query(genie_query)
            
            # Display results
            st.success("✅ Genie Response:")
            if result.get('dataframe'):
                st.dataframe(result['dataframe'])
            if result.get('visualization'):
                st.plotly_chart(result['visualization'])
            st.markdown(result.get('explanation', ''))
```

---

### **Option 3: Suggested Questions (Best UX)**

Add **pre-built Genie queries** as clickable buttons:

```python
# In pages/03_🏥_Prior_Authorization.py

st.subheader("🔮 Quick Insights with Genie")

col1, col2, col3 = st.columns(3)

with col1:
    if st.button("📈 Approval Trends"):
        query = "Show PA approval trends over the last 3 months"
        # Execute Genie query

with col2:
    if st.button("⏱️ Decision Times"):
        query = "What's the average decision time by urgency level?"
        # Execute Genie query

with col3:
    if st.button("🏥 Top Procedures"):
        query = "What are the top 10 most common PA procedures?"
        # Execute Genie query
```

---

## 🔧 **Technical Implementation**

### **Tables Genie Can Query:**

```sql
-- RTPA Tables (in my_catalog.payor_pa)
my_catalog.payor_pa.prior_authorizations
my_catalog.payor_pa.clinical_guidelines
my_catalog.payor_pa.pa_decision_log
my_catalog.payor_pa.pa_analytics_summary  -- View
my_catalog.payor_pa.pa_members
my_catalog.payor_pa.pa_providers

-- Original Tables (if in same catalog)
my_catalog.payer_silver.members
my_catalog.payer_silver.claims
my_catalog.payer_silver.providers
```

### **Genie Configuration:**

Make sure your Genie space has access to the `my_catalog.payor_pa` schema:

1. **Go to Databricks Genie Space**
2. **Settings** → **Data Access**
3. **Add Schema:** `my_catalog.payor_pa`
4. **Save & Sync**

---

## 📋 **Example Genie Queries to Test**

### **Basic Queries:**
1. "How many PAs are in the system?"
2. "Show me all approved PAs"
3. "What's the average decision time?"

### **Intermediate Queries:**
4. "Show PA approval rates by procedure type"
5. "Which providers submit the most PAs?"
6. "What are the top denial reasons?"

### **Advanced Queries:**
7. "Compare decision times between emergency and standard PAs"
8. "Show monthly PA volume trends with approval rates"
9. "Which procedure codes have the highest auto-approval rates?"
10. "Analyze PA patterns for members with chronic conditions"

---

## 🎯 **Recommended Next Steps**

### **Immediate (5 minutes):**
1. ✅ Configure Genie space to access `my_catalog.payor_pa` schema
2. ✅ Test basic queries in Genie UI
3. ✅ Verify Genie can see all RTPA tables

### **Short-term (30 minutes):**
1. Add "Ask Genie" section to PA Analytics tab
2. Create 5-10 suggested questions as buttons
3. Test queries through the Streamlit app

### **Long-term (1-2 hours):**
1. Build a "PA Insights Dashboard" powered by Genie
2. Add natural language query interface
3. Create saved queries/reports
4. Add visualizations for Genie results

---

## 💡 **Key Benefits of Using Genie for RTPA**

| Benefit | Description |
|---------|-------------|
| **Natural Language** | No SQL required - ask questions in plain English |
| **Real-Time** | Query live data instantly |
| **Complex Analytics** | Handles joins, aggregations, trends automatically |
| **Self-Service** | Empowers non-technical users to explore data |
| **Governed** | Respects Unity Catalog permissions |
| **Scalable** | Handles large datasets efficiently |

---

## 🚀 **Demo Script with Genie**

### **Scenario: PA Review Meeting**

**Context:** Weekly PA operations review meeting

1. **Opening Question:**
   - "Genie, show me PA volume and approval rates for the past week"
   - *Genie displays table with daily breakdown*

2. **Drill-Down:**
   - "Which procedure types had the most denials?"
   - *Genie shows top 5 procedures with denial reasons*

3. **Performance Check:**
   - "What's our average PA decision time compared to last month?"
   - *Genie shows comparison with trend*

4. **Action Items:**
   - "Show me all PAs pending review for more than 24 hours"
   - *Genie lists specific PA IDs and details*

**Result:** 5-minute data-driven meeting instead of 30 minutes of manual report generation!

---

## 📚 **Additional Resources**

- [Databricks Genie Documentation](https://docs.databricks.com/en/genie/index.html)
- [Unity Catalog Integration](https://docs.databricks.com/en/data-governance/unity-catalog/index.html)
- [MCP Genie Server Docs](https://docs.databricks.com/en/mcp/genie-mcp-server.html)

---

**Last Updated:** October 5, 2025  
**Maintained By:** Healthcare AI Team  
**Questions?** Ask in #healthcare-ai-support
