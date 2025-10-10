# PA Analytics - Comprehensive Fix Plan

## 🎯 Root Cause Identified!

### Problem:
- ✅ **Database HAS data:** 50 PA records exist
- ❌ **Date range mismatch:** Sample data is from Oct-Nov 2024, but query searches last 30 days from today (Sept-Oct 2025)
- **Result:** Query returns 0 records due to date range not matching data

### Verification:
```sql
Query: 2025-09-09 to 2025-10-09  →  Result: 0 PAs
Query: 2024-01-01 to 2025-10-09  →  Result: 50 PAs ✅
```

---

## 📋 Step-by-Step Fix Plan

### PHASE 1: Fix Default Date Range (5 minutes)

#### Current Code (WRONG):
```python
start_date = (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d')
end_date = datetime.now().strftime('%Y-%m-%d')
```

#### Fixed Code:
**Option A: Use wider date range to capture all data**
```python
start_date = '2024-01-01'  # Start from beginning of 2024
end_date = datetime.now().strftime('%Y-%m-%d')
```

**Option B: Query for ALL data (no date filter)**
```python
start_date = '2020-01-01'  # Far back enough to get everything
end_date = '2030-12-31'    # Far forward enough
```

**Option C: Auto-detect date range from data** (BEST)
```python
# First query to get min/max dates from data
# Then use those for analytics
```

---

### PHASE 2: Add Date Range Selector (10 minutes)

#### Add UI Controls:
```python
# In create_pa_analytics_tab()

st.markdown("### 📊 PA Analytics Dashboard")

# Date range selector
col1, col2, col3 = st.columns([2, 2, 1])

with col1:
    default_start = datetime(2024, 1, 1)  # Where sample data starts
    start_date_input = st.date_input(
        "Start Date",
        value=default_start,
        help="Select start date for analytics"
    )

with col2:
    end_date_input = st.date_input(
        "End Date", 
        value=datetime.now(),
        help="Select end date for analytics"
    )

with col3:
    st.markdown("<br>", unsafe_allow_html=True)  # Spacing
    if st.button("📊 Load Analytics", type="primary", use_container_width=True):
        # Trigger analytics load
        if 'pa_analytics_data' in st.session_state:
            del st.session_state.pa_analytics_data
        if 'analytics_loaded' in st.session_state:
            del st.session_state.analytics_loaded

# Quick preset buttons
col1, col2, col3, col4 = st.columns(4)
with col1:
    if st.button("📅 Last 30 Days"):
        st.session_state.analytics_start_date = datetime.now() - timedelta(days=30)
        st.session_state.analytics_end_date = datetime.now()
        st.rerun()
with col2:
    if st.button("📅 Last 90 Days"):
        st.session_state.analytics_start_date = datetime.now() - timedelta(days=90)
        st.session_state.analytics_end_date = datetime.now()
        st.rerun()
with col3:
    if st.button("📅 This Year"):
        st.session_state.analytics_start_date = datetime(datetime.now().year, 1, 1)
        st.session_state.analytics_end_date = datetime.now()
        st.rerun()
with col4:
    if st.button("📅 All Time"):
        st.session_state.analytics_start_date = datetime(2020, 1, 1)
        st.session_state.analytics_end_date = datetime.now()
        st.rerun()

# Use the selected or session state dates
start_date = start_date_input.strftime('%Y-%m-%d')
end_date = end_date_input.strftime('%Y-%m-%d')
```

---

### PHASE 3: Improve Data Loading (5 minutes)

#### Add Better Feedback:
```python
# Show data source info
st.caption(f"📅 Analyzing PAs from {start_date} to {end_date}")

with st.spinner(f"Loading PA analytics for {start_date} to {end_date}..."):
    result = st.session_state.rtpa_agent.uc_functions_client.get_pa_analytics(
        start_date=start_date,
        end_date=end_date
    )
    
    if result.get('success'):
        # Parse and display
        st.success(f"✅ Loaded analytics successfully!")
    else:
        st.error(f"❌ Error loading analytics: {result.get('error', 'Unknown error')}")
```

---

### PHASE 4: Add Detailed PA Records View (15 minutes)

#### Add Records Table:
```python
# After analytics metrics, add detailed view

st.markdown("---")
st.markdown("### 📋 Recent PA Records")

# Query individual PA records
try:
    # Create a new UC function or query via Genie
    query = f"""
    SELECT 
        pa_id,
        member_id,
        procedure_code,
        procedure_description,
        requested_date,
        decision,
        urgency,
        decision_time_seconds,
        status
    FROM rtpa_catalog.payor_pa.prior_authorizations
    WHERE requested_date BETWEEN '{start_date}' AND '{end_date}'
    ORDER BY requested_date DESC
    LIMIT 10
    """
    
    # Use Genie to query
    result = st.session_state.rtpa_agent.genie_client.query_genie(
        f"Show me the most recent 10 PA records from the table. {query}"
    )
    
    if result.get('success'):
        # Display as table
        st.dataframe(result.get('result'))
    else:
        st.info("Click 'PA Lookup & Search' tab to view individual records")
        
except Exception as e:
    st.info("Use 'PA Lookup & Search' tab for detailed record view")
```

---

### PHASE 5: Add Visualizations (20 minutes)

#### Add Charts:
```python
import plotly.express as px
import plotly.graph_objects as go
import pandas as pd

# After metrics display

st.markdown("---")
st.markdown("### 📈 Trends & Insights")

# Create visualizations
col1, col2 = st.columns(2)

with col1:
    # Decision breakdown pie chart
    st.markdown("#### Decision Distribution")
    
    chart_data = pd.DataFrame({
        'Status': ['Approved', 'Pending Review', 'Denied'],
        'Count': [approved, pending_review, denied],
        'Percentage': [approved_pct, pending_pct, denied_pct]
    })
    
    fig = px.pie(
        chart_data, 
        values='Count', 
        names='Status',
        color='Status',
        color_discrete_map={
            'Approved': '#22c55e',
            'Pending Review': '#f59e0b', 
            'Denied': '#ef4444'
        },
        hole=0.4  # Donut chart
    )
    fig.update_traces(textposition='inside', textinfo='percent+label')
    st.plotly_chart(fig, use_container_width=True)

with col2:
    # Approval rate gauge
    st.markdown("#### Approval Rate")
    
    approval_rate = (approved / total_pas * 100) if total_pas > 0 else 0
    
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=approval_rate,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "Approval %", 'font': {'size': 20}},
        delta={'reference': 85, 'increasing': {'color': "green"}},
        gauge={
            'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "darkblue"},
            'bar': {'color': "#22c55e"},
            'bgcolor': "white",
            'borderwidth': 2,
            'bordercolor': "gray",
            'steps': [
                {'range': [0, 50], 'color': '#fee2e2'},
                {'range': [50, 75], 'color': '#fef3c7'},
                {'range': [75, 100], 'color': '#d1fae5'}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 90
            }
        }
    ))
    fig.update_layout(height=300)
    st.plotly_chart(fig, use_container_width=True)

# Performance metrics
st.markdown("#### ⚡ Performance Trends")

# Mock time series data (replace with real query)
dates = pd.date_range(start=start_date, end=end_date, periods=10)
trend_data = pd.DataFrame({
    'Date': dates,
    'Approved': [40, 42, 45, 43, 46, 44, 47, 45, 48, 45],
    'Pending': [8, 7, 5, 6, 4, 5, 3, 5, 2, 5],
    'Denied': [2, 1, 0, 1, 0, 1, 0, 0, 0, 0]
})

fig = px.area(
    trend_data, 
    x='Date', 
    y=['Approved', 'Pending', 'Denied'],
    color_discrete_map={
        'Approved': '#22c55e',
        'Pending': '#f59e0b',
        'Denied': '#ef4444'
    }
)
fig.update_layout(
    hovermode='x unified',
    yaxis_title='Number of PAs',
    legend_title='Status'
)
st.plotly_chart(fig, use_container_width=True)
```

---

## 🚀 Implementation Order

### Priority 1: Fix Date Range (DO FIRST - 5 min)
1. Update default date range to '2024-01-01' 
2. Test that analytics load
3. Commit and verify

### Priority 2: Add Date Selector (10 min)
1. Add date input controls
2. Add preset buttons (All Time, This Year, etc.)
3. Test switching date ranges

### Priority 3: Improve UX (10 min)
1. Add loading indicators
2. Show date range being queried
3. Add success/error messages

### Priority 4: Add Visualizations (20 min)
1. Pie chart for decision distribution
2. Gauge for approval rate
3. Area chart for trends

### Priority 5: Add Detail View (15 min)
1. Show recent PA records table
2. Link to PA Lookup for details

---

## 🧪 Testing Plan

### Test 1: Verify Data Loads
- [ ] Navigate to Analytics tab
- [ ] Should see 50 PAs, 45 approved, 5 pending
- [ ] No "No data" message

### Test 2: Test Date Range Selector
- [ ] Click "All Time" → See 50 PAs
- [ ] Click "Last 30 Days" → See 0 PAs (expected)
- [ ] Select 2024-10-01 to 2024-11-30 → See 50 PAs

### Test 3: Test Visualizations
- [ ] Pie chart shows correct percentages
- [ ] Gauge shows ~90% approval rate
- [ ] No errors rendering charts

### Test 4: Test Refresh
- [ ] Click refresh button
- [ ] Data reloads without errors
- [ ] Metrics stay consistent

---

## 📝 Code Changes Required

### File: `pages/02_🏥_Prior_Authorization.py`

**Line ~450-460:** Update date range
```python
# CHANGE FROM:
start_date = (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d')

# CHANGE TO:
start_date = '2024-01-01'  # Or add date selector
```

---

## ✅ Success Criteria

- [ ] Analytics load with real data (50 PAs)
- [ ] All metrics display correctly
- [ ] No division by zero errors
- [ ] Date range selector works
- [ ] Visualizations render properly
- [ ] Refresh button works
- [ ] Performance is good (<5 sec load)

---

**Next Step:** Implement Priority 1 - Fix the date range!

