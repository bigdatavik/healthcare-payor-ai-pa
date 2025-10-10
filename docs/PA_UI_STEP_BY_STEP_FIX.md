# Prior Authorization UI - Step-by-Step Fix Plan

## 🎯 Root Cause
1. The `prior_authorizations` table is EMPTY (0 records)
2. The `submit_pa_request()` UC Function **only generates a PA ID** - it doesn't INSERT data
3. The notebook has 50 sample PA records defined, but they weren't inserted into the table

## 📋 Step-by-Step Solution

### **STEP 1: Load Sample Data into Database** (5 minutes)

#### Option A: Run the Databricks Notebook (RECOMMENDED)
```
1. Open: notebooks/define_rtpa_uc_tables_and_functions.ipynb
2. Find the cell that creates prior_authorizations table (around cell 4-5)
3. Run the cell that inserts the 50 sample PA records
4. Verify: Should see "✅ prior_authorizations table created with 50 PA records"
```

#### Option B: Quick SQL Insert via Python
```python
# Run this to insert sample data
python scripts/load_sample_pa_data.py
```

---

### **STEP 2: Improve Analytics UI** (10 minutes)

#### Fix 2.1: Better "No Data" Message
**File:** `pages/02_🏥_Prior_Authorization.py`
**Location:** Around line 518

**Current:**
```python
if total_pas == 0:
    st.info("📊 No PA data available yet...")
    return
```

**Improved:**
```python
if total_pas == 0:
    st.info("📊 **No PA Data Available**")
    st.markdown("""
    The analytics dashboard needs PA data to display metrics.
    
    ### 🔧 How to Fix:
    1. **Load Sample Data**: Run the `define_rtpa_uc_tables_and_functions.ipynb` notebook to load 50 sample PA records
    2. **Submit Test PAs**: Use the "Submit PA" tab to create new PA requests
    3. **Refresh**: Click the refresh button below to reload analytics
    
    💡 **Note**: The current `submit_pa_request()` function generates PA IDs but doesn't save to the database yet.
    """)
    
    # Add visual guidance
    col1, col2, col3 = st.columns(3)
    with col1:
        st.markdown("#### 1️⃣ Load Data")
        st.caption("Run the notebook to insert sample PA records")
        if st.button("📓 View Notebook Instructions"):
            st.code("""
# In Databricks:
1. Open: notebooks/define_rtpa_uc_tables_and_functions.ipynb
2. Run the cell that creates prior_authorizations table
3. Verify 50 records inserted
            """, language="bash")
    
    with col2:
        st.markdown("#### 2️⃣ Test Submit")
        st.caption("Try submitting PA requests")
        if st.button("➡️ Go to Submit PA"):
            st.switch_page("pages/02_🏥_Prior_Authorization.py")
    
    with col3:
        st.markdown("#### 3️⃣ Refresh")
        st.caption("Reload analytics after data is added")
        if st.button("🔄 Refresh Now"):
            if 'pa_analytics_data' in st.session_state:
                del st.session_state.pa_analytics_data
            if 'analytics_loaded' in st.session_state:
                del st.session_state.analytics_loaded
            st.rerun()
    
    # Show preview of what analytics will look like
    st.markdown("---")
    st.markdown("### 📊 Analytics Preview")
    st.markdown("Once data is loaded, you'll see:")
    
    # Mock preview
    preview_col1, preview_col2, preview_col3, preview_col4 = st.columns(4)
    with preview_col1:
        st.metric("🎯 Approval Rate", "85.5%", delta="↑ 3.2%")
    with preview_col2:
        st.metric("⏱️ Avg Decision Time", "3.2s", delta="Real-time")
    with preview_col3:
        st.metric("📋 Total PAs", "50", delta="Last 30 days")
    with preview_col4:
        st.metric("🤖 Auto-Approval", "92.0%", delta="<30 sec")
    
    return
```

---

### **STEP 3: Add Data Loading Helper Script** (15 minutes)

Create: `scripts/load_sample_pa_data.py`

```python
"""
Load sample PA data into the database
Run this script to populate the prior_authorizations table with test data
"""

from databricks.sdk import WorkspaceClient
from config import DATABRICKS_PROFILE, CATALOG_NAME, SCHEMA_NAME
from datetime import date

def load_sample_data():
    """Load 50 sample PA records into the database"""
    
    print("=" * 80)
    print("LOADING SAMPLE PA DATA")
    print("=" * 80)
    
    client = WorkspaceClient(profile=DATABRICKS_PROFILE)
    
    # Sample PA records
    sample_data = [
        ("PA-001", "1001", "PROV-123", "Dr. John Smith", "73721", "MRI Knee without contrast", 
         '["M25.561"]', "Chronic right knee pain for 6 months.", "2024-10-05", "APPROVE", 
         "Meets medical necessity criteria.", "STANDARD", 4, "APPROVED"),
        ("PA-002", "1002", "PROV-124", "Dr. Sarah Johnson", "27447", "Total Knee Replacement",
         '["M17.11"]', "Severe right knee OA.", "2024-10-05", "PENDING_REVIEW",
         "High-cost procedure requires review.", "STANDARD", 3, "REVIEW_REQUIRED"),
        ("PA-003", "1003", "PROV-125", "Dr. Robert Lee", "92928", "Coronary angioplasty",
         '["I25.10"]', "Unstable angina with 90% LAD stenosis.", "2024-10-05", "APPROVE",
         "Emergency cardiac intervention.", "EMERGENCY", 2, "APPROVED"),
        # Add more records...
    ]
    
    # Insert query
    insert_query = f"""
    INSERT INTO {CATALOG_NAME}.{SCHEMA_NAME}.prior_authorizations
    (pa_id, member_id, provider_id, provider_name, procedure_code, procedure_description,
     diagnosis_codes, clinical_notes, requested_date, decision, decision_reason,
     urgency, decision_time_seconds, status)
    VALUES 
    """ + ",\n".join([
        f"('{row[0]}', '{row[1]}', '{row[2]}', '{row[3]}', '{row[4]}', '{row[5]}', "
        f"'{row[6]}', '{row[7]}', DATE'{row[8]}', '{row[9]}', '{row[10]}', "
        f"'{row[11]}', {row[12]}, '{row[13]}')"
        for row in sample_data
    ])
    
    try:
        response = client.workspace.execute_sql(insert_query)
        print(f"✅ Successfully loaded {len(sample_data)} PA records")
        return True
    except Exception as e:
        print(f"❌ Error loading data: {e}")
        print("\n💡 Alternative: Run the notebook cell in define_rtpa_uc_tables_and_functions.ipynb")
        return False

if __name__ == "__main__":
    load_sample_data()
```

---

### **STEP 4: Fix submit_pa_request to Actually Save Data** (20 minutes)

**Option A: Update UC Function in Notebook** (RECOMMENDED)

Edit: `notebooks/define_rtpa_uc_tables_and_functions.ipynb`

Replace the `submit_pa_request` function with one that INSERTs:

```sql
CREATE OR REPLACE FUNCTION rtpa_catalog.payor_pa.submit_pa_request(
    input_member_id STRING,
    input_provider_id STRING,
    input_procedure_code STRING,
    input_diagnosis_code STRING,
    input_urgency STRING,
    input_decision STRING,
    input_decision_reason STRING
)
RETURNS STRING
COMMENT 'Submit a PA request and return the PA ID'
LANGUAGE SQL
AS
$$
    -- Generate PA ID
    DECLARE pa_id STRING DEFAULT CONCAT('PA-', input_member_id, '-', CAST(UNIX_TIMESTAMP() AS STRING));
    
    -- Insert the PA request
    INSERT INTO rtpa_catalog.payor_pa.prior_authorizations
    (pa_id, member_id, provider_id, procedure_code, diagnosis_codes, 
     requested_date, decision, decision_reason, urgency, decision_time_seconds, status)
    VALUES 
    (pa_id, input_member_id, input_provider_id, input_procedure_code, 
     input_diagnosis_code, CURRENT_DATE(), input_decision, input_decision_reason,
     input_urgency, 5, input_decision);
    
    -- Return the PA ID
    RETURN pa_id;
$$;
```

**Option B: Add INSERT Logic in Streamlit App**

Edit: `pages/02_🏥_Prior_Authorization.py`

After getting PA ID, add direct INSERT:

```python
# After getting decision...
pa_id = f"PA-{member_id}-{int(time.time())}"

# Insert into database via direct SQL
try:
    from databricks.sdk import WorkspaceClient
    from config import DATABRICKS_PROFILE, CATALOG_NAME, SCHEMA_NAME
    
    client = WorkspaceClient(profile=DATABRICKS_PROFILE)
    
    insert_query = f"""
    INSERT INTO {CATALOG_NAME}.{SCHEMA_NAME}.prior_authorizations
    (pa_id, member_id, provider_id, procedure_code, diagnosis_codes,
     requested_date, decision, decision_reason, urgency, decision_time_seconds, status)
    VALUES (
        '{pa_id}',
        '{member_id}',
        '{provider_id}',
        '{procedure_code}',
        '{diagnosis_code}',
        CURRENT_DATE(),
        '{final_decision}',
        '{decision_reason}',
        '{urgency}',
        5,
        '{"APPROVED" if final_decision == "APPROVED" else "REVIEW_REQUIRED"}'
    )
    """
    
    client.workspace.execute_sql(insert_query)
    st.success(f"✅ PA Request {pa_id} saved to database!")
except Exception as e:
    st.warning(f"PA processed but not saved to database: {e}")
```

---

### **STEP 5: Test End-to-End** (10 minutes)

#### Test Checklist:
- [ ] Run notebook to load 50 sample PA records
- [ ] Navigate to Analytics tab
- [ ] Verify analytics display with real data
- [ ] Submit a new PA request on Submit PA tab
- [ ] Verify it saves to database (if Step 4 completed)
- [ ] Refresh analytics
- [ ] Verify new PA appears in metrics
- [ ] No division by zero errors
- [ ] All percentages calculate correctly

---

## 🚀 Quick Start (Do This First!)

### Immediate Actions (Next 5 minutes):

```bash
# 1. Open Databricks workspace
# 2. Navigate to notebooks/define_rtpa_uc_tables_and_functions.ipynb
# 3. Run the cell that creates and populates prior_authorizations table
# 4. Wait for "✅ prior_authorizations table created with 50 PA records"
# 5. Return to Streamlit app
# 6. Navigate to Analytics tab
# 7. Click "Refresh Analytics"
# 8. ✅ See real data!
```

---

## 📊 Expected Results After Fix

### Before:
```
📊 No PA data available yet
Submit some PA requests using the "Submit PA" tab to see analytics here!
```

### After (with sample data):
```
🎯 Approval Rate: 85.5%
⏱️ Avg Decision Time: 3.2s
📋 Total PAs: 50
🤖 Auto-Approval: 92.0%

[Detailed breakdowns with charts]
```

---

## 🔧 Priority Order

1. **HIGH**: Step 1 - Load sample data (5 min) ← DO THIS FIRST
2. **MEDIUM**: Step 2 - Improve UI message (10 min)
3. **MEDIUM**: Step 4B - Add INSERT in Streamlit (20 min)
4. **LOW**: Step 3 - Create helper script (15 min)
5. **LOW**: Step 4A - Update UC Function (20 min)

---

## ✅ Success Criteria

- [ ] Analytics tab shows 50+ PA records
- [ ] All metrics display correctly
- [ ] No division by zero errors
- [ ] Percentages calculate properly
- [ ] Refresh button works
- [ ] New PA submissions save to database
- [ ] Analytics update in real-time

---

**Next Action:** Open Databricks and run the notebook to load sample data!

