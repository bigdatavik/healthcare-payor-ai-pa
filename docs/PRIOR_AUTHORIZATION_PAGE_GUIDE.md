# 🏥 Prior Authorization Page - Complete User Guide

**Page:** Third page (🏥 Prior Authorization) of the Healthcare Payor AI System  
**Purpose:** Submit and manage real-time prior authorization requests

---

## 📋 **Page Overview**

The Prior Authorization page has **4 tabs**:

1. **📝 Submit PA Request** - Submit new PA requests
2. **📊 PA Analytics** - View metrics and dashboards
3. **📚 Clinical Guidelines** - Search guidelines by procedure
4. **📋 Recent Decisions** - View recent PA decisions

---

## 🎯 **Prerequisites**

**To use this page, you MUST have:**
- ✅ Run the RTPA notebook in Databricks
- ✅ Created UC tables (`prior_authorizations`, `clinical_guidelines`, etc.)
- ✅ Created UC functions (`check_pa_eligibility`, `submit_pa_request`, etc.)

**If you haven't run the notebook yet:**
- The page will load but show errors when trying to access data
- Submit button won't work
- Analytics will be empty

---

## 📝 **Tab 1: Submit PA Request**

### **Purpose:**
Submit new prior authorization requests and get instant AI-powered decisions.

### **How to Use:**

#### **Step 1: Fill in Patient Information**

**Left Column:**
- **Member ID:** Enter member ID (e.g., `1001`)
  - Default: `1001` (pre-filled for testing)
  - Format: 4-digit number
  
- **CPT Procedure Code:** Select from dropdown
  - Options include:
    - `73721` - MRI Knee without contrast
    - `72148` - MRI Lumbar spine
    - `27447` - Total Knee Replacement
    - `93458` - Cardiac Catheterization
    - `45378` - Colonoscopy
    - And more...

- **Diagnosis Codes (ICD-10):** Enter comma-separated codes
  - Example: `M25.561` (Pain in right knee)
  - Example: `I25.10` (Atherosclerotic heart disease)
  
- **Urgency Level:** Select from dropdown
  - **STANDARD** - Normal processing (72 hours)
  - **URGENT** - Fast processing (24 hours)
  - **EMERGENCY** - Immediate processing (1 hour)

**Right Column:**
- **Provider ID:** Enter provider ID (e.g., `PROV-123`)
  - Default: `PROV-123` (pre-filled)
  - Format: PROV-XXX

- **Provider Name:** Enter provider name
  - Default: `Dr. John Smith`

- **Clinical Notes:** Describe the clinical situation
  - Example: "Patient has chronic knee pain for 6 months. Failed PT and NSAIDs. Clinical exam shows effusion."
  - Be specific about:
    - Duration of symptoms
    - Failed treatments
    - Clinical findings
    - Medical necessity

- **Service Date:** Select date of service
  - Default: Today's date
  - Must be future date for planned procedures

#### **Step 2: Click "Submit PA Request"**

The system will:
1. ✅ Show a spinner: "Processing PA request..."
2. ✅ Display progress bar (simulated processing)
3. ✅ Make decision in 3-5 seconds
4. ✅ Show result with detailed information

#### **Step 3: Review Decision**

**Decision Types:**

**🟢 APPROVED** (Green box)
- PA is approved
- Shows:
  - PA ID (e.g., `PA-051`)
  - Decision time (e.g., 4 seconds)
  - Approval reasoning
  - Summary of request
  - Relevant guidelines
  - Next steps

**🟡 PENDING_REVIEW** (Yellow box)
- PA needs manual review
- Shows:
  - PA ID
  - Reason for review
  - What's needed
  - Expected timeline

**🔴 DENIED** (Red box)
- PA is denied
- Shows:
  - PA ID
  - Denial reason
  - Missing requirements
  - Appeal process

---

### **Example: Submit a Test PA**

**Scenario:** MRI Knee for chronic pain

**Fill in:**
- Member ID: `1001`
- Procedure: `73721 - MRI Knee without contrast`
- Diagnosis: `M25.561`
- Urgency: `STANDARD`
- Provider ID: `PROV-123`
- Provider Name: `Dr. John Smith`
- Clinical Notes: `Patient has chronic right knee pain for 6 months. Failed conservative treatment with PT and NSAIDs for 3 months. Clinical exam shows effusion and limited ROM. X-ray shows no fracture.`
- Service Date: Tomorrow's date

**Click:** "Submit PA Request"

**Expected Result:** 
- ✅ **APPROVED** in 4 seconds
- Reasoning: "Meets medical necessity criteria per guideline G-2024-MRI-001. Failed conservative treatment documented."

---

## 📊 **Tab 2: PA Analytics**

### **Purpose:**
View real-time metrics and analytics about PA performance.

### **What You'll See:**

#### **Date Range Selector**
- Select start and end dates
- Default: Last 30 days
- Updates all metrics when changed

#### **Key Metrics (4 Cards)**

**1. Total PAs**
- Count of all PA requests in date range
- Example: `50 PAs`

**2. Approval Rate**
- Percentage of approved PAs
- Example: `87.2%` (43 approved / 50 total)
- Target: 85-90%

**3. Avg Decision Time**
- Average time to make decision
- Example: `4.2 seconds`
- Target: <5 seconds

**4. Auto-Approval Rate**
- Percentage of PAs auto-approved by AI
- Example: `78.0%` (39 auto / 50 total)
- Target: 75%+

#### **PA Status Distribution (Bar Chart)**
- Visual breakdown by status:
  - APPROVED (green)
  - DENIED (red)
  - PENDING (yellow)
  - REVIEW_REQUIRED (orange)

#### **Top Procedures (Table)**
- Shows most common procedure codes
- Columns:
  - Procedure Code (e.g., 73721)
  - Count (e.g., 15)
  - Approval Rate (e.g., 93.3%)

#### **Cost Savings Calculation**
- Shows ROI from automation:
  - Manual review cost: $40/PA
  - AI decision cost: $5/PA
  - Savings per PA: $35
  - Total savings: $1,750 (for 50 PAs)

---

### **How to Use Analytics:**

**1. Weekly Review:**
```
- Set date range to last 7 days
- Check approval rate (target: 85%+)
- Review top denied procedures
- Calculate weekly savings
```

**2. Monthly Report:**
```
- Set date range to last 30 days
- Export metrics for reporting
- Compare to previous month
- Identify trends
```

**3. Performance Monitoring:**
```
- Check avg decision time (target: <5 sec)
- Monitor auto-approval rate (target: 75%+)
- Review status distribution
- Identify bottlenecks
```

---

## 📚 **Tab 3: Clinical Guidelines**

### **Purpose:**
Search and view clinical guidelines for procedures.

### **What You'll See:**

#### **Search Box**
- Enter procedure code or name
- Example: `73721` or `MRI Knee`

#### **Sample Guideline (Expandable)**
- Shows example guideline for MRI Knee
- Click to expand/collapse
- Includes:
  - Procedure description
  - Clinical indications
  - Required documentation
  - Exclusion criteria
  - Special considerations

### **How to Use:**

**1. Before Submitting PA:**
```
- Search for procedure code
- Review clinical criteria
- Ensure request meets requirements
- Document accordingly
```

**2. Understanding Denials:**
```
- Look up denied procedure
- Review what's required
- Identify missing documentation
- Prepare appeal
```

**3. Provider Education:**
```
- Share guidelines with providers
- Explain requirements
- Improve submission quality
```

---

### **Example Guidelines Available:**

**MRI Knee (73721):**
- Duration: 3+ months pain
- Failed treatment: PT and NSAIDs
- Clinical exam: Effusion, limited ROM
- Exclusions: Recent trauma, infection

**Cardiac Catheterization (93458):**
- Indications: Chest pain, abnormal stress test
- Documentation: Cardiac history, prior testing
- Risk factors: Diabetes, hypertension

**Total Knee Replacement (27447):**
- Severity: Severe arthritis, failed conservative care
- Imaging: X-ray showing joint damage
- Duration: 6+ months symptoms

---

## 📋 **Tab 4: Recent Decisions**

### **Purpose:**
View list of recent PA decisions for audit and review.

### **What You'll See:**

#### **Recent Decisions Table**
Columns:
- **PA ID:** Unique identifier (e.g., PA-001)
- **Member ID:** Patient identifier (e.g., 1001)
- **Procedure:** CPT code (e.g., 73721)
- **Decision:** APPROVE/DENY/PENDING
- **Date:** When submitted
- **Decision Time:** How long it took (seconds)

#### **Export Button**
- Download table as CSV
- Use for reporting, analysis, audits

### **How to Use:**

**1. Daily Review:**
```
- Check recent decisions
- Verify accuracy
- Identify patterns
- Flag issues
```

**2. Audit Trail:**
```
- Export decisions for period
- Review for compliance
- Document decision rationale
- Prepare for audits
```

**3. Quality Assurance:**
```
- Sample random decisions
- Verify against guidelines
- Check documentation
- Improve process
```

---

## 🎯 **Common Workflows**

### **Workflow 1: Submit New PA Request**

1. Navigate to **"📝 Submit PA Request"** tab
2. Fill in all required fields (marked with *)
3. Enter detailed clinical notes
4. Click "Submit PA Request"
5. Wait 3-5 seconds for decision
6. Review result and take action
7. If approved: Notify provider
8. If denied: Review guidelines and appeal if appropriate

---

### **Workflow 2: Weekly Performance Review**

1. Navigate to **"📊 PA Analytics"** tab
2. Set date range to last 7 days
3. Review key metrics:
   - Total PAs submitted
   - Approval rate (target: 85%+)
   - Avg decision time (target: <5 sec)
   - Auto-approval rate (target: 75%+)
4. Check status distribution chart
5. Review top procedures table
6. Calculate cost savings
7. Document findings for team meeting

---

### **Workflow 3: Provider Support Call**

**Scenario:** Provider calls asking about PA requirements

1. Navigate to **"📚 Clinical Guidelines"** tab
2. Search for procedure code
3. Review guideline with provider
4. Explain requirements:
   - Clinical indications
   - Required documentation
   - Exclusion criteria
5. Answer questions
6. If PA already submitted:
   - Go to **"📋 Recent Decisions"** tab
   - Find PA by ID or member ID
   - Review decision and reasoning
   - Explain next steps

---

### **Workflow 4: Denial Review & Appeal**

**Scenario:** PA was denied, need to review

1. Navigate to **"📋 Recent Decisions"** tab
2. Find denied PA in table
3. Note PA ID and denial reason
4. Go to **"📚 Clinical Guidelines"** tab
5. Review guideline for that procedure
6. Compare request to requirements
7. Identify what's missing:
   - Documentation?
   - Clinical criteria not met?
   - Exclusion criteria present?
8. Options:
   - **Resubmit** with additional documentation
   - **Appeal** if criteria were met
   - **Deny** if appropriately denied

---

## 💡 **Pro Tips**

### **1. Use Detailed Clinical Notes**
✅ Good:
```
"Patient has chronic right knee pain for 8 months. Failed conservative 
treatment including 12 weeks of physical therapy and trial of NSAIDs 
(ibuprofen 800mg TID) for 6 weeks. Clinical exam shows moderate effusion, 
crepitus, and limited ROM (flexion to 90 degrees). X-ray shows mild 
degenerative changes but no acute fracture."
```

❌ Bad:
```
"Knee pain. Needs MRI."
```

### **2. Select Appropriate Urgency**
- **STANDARD:** Routine procedures, stable conditions
- **URGENT:** Worsening symptoms, time-sensitive
- **EMERGENCY:** Life-threatening, immediate need

### **3. Include Relevant Diagnosis Codes**
- Use specific ICD-10 codes
- Include all relevant diagnoses
- Example: `M25.561, M17.11` (knee pain + osteoarthritis)

### **4. Monitor Key Metrics**
- **Approval Rate:** Should be 85-90%
  - Too low: Review guidelines, improve documentation
  - Too high: May be approving inappropriately
- **Decision Time:** Should be <5 seconds
  - Slower: Check system performance
- **Auto-Approval Rate:** Should be 75%+
  - Lower: Review guidelines, improve AI model

### **5. Use Analytics for Improvement**
- Identify top denied procedures
- Review guidelines for those procedures
- Educate providers on requirements
- Improve submission quality

---

## 🚨 **Troubleshooting**

### **Issue: "Error loading data" or "Table not found"**

**Cause:** RTPA notebook not run in Databricks

**Solution:**
1. Upload `notebooks/define_rtpa_uc_tables_and_functions.ipynb` to Databricks
2. Run all cells
3. Verify tables created: `prior_authorizations`, `clinical_guidelines`, etc.
4. Refresh Streamlit page

---

### **Issue: Submit button doesn't work**

**Cause:** UC functions not created

**Solution:**
1. Check notebook completed successfully
2. Verify functions exist:
   - `check_pa_eligibility`
   - `submit_pa_request`
   - `get_clinical_guideline`
3. Check `config.py` has correct catalog/schema

---

### **Issue: Analytics show no data**

**Cause:** No PA records in database

**Solution:**
1. Verify notebook created sample data (50 PAs)
2. Check date range in analytics (expand to last 90 days)
3. Submit test PA to create new record

---

### **Issue: Guidelines not showing**

**Cause:** Knowledge Assistant not configured or Volume not created

**Solution:**
1. Check notebook created Volume: `/Volumes/my_catalog/payor_pa/rtpa_knowledge/`
2. Verify files exist:
   - `pa_clinical_guidelines.txt`
   - `pa_policies_procedures.txt`
3. Check Knowledge Assistant endpoint is configured in `config.py`

---

## 📊 **Expected Performance**

| Metric | Target | Acceptable | Poor |
|--------|--------|------------|------|
| **Decision Time** | <3 sec | 3-5 sec | >5 sec |
| **Approval Rate** | 85-90% | 80-85% | <80% |
| **Auto-Approval Rate** | 75%+ | 70-75% | <70% |
| **Accuracy** | 95%+ | 90-95% | <90% |

---

## 🎓 **Training Exercises**

### **Exercise 1: Submit 5 Test PAs (15 min)**

Submit PAs for different scenarios:
1. MRI Knee - Standard urgency, meets criteria → Should APPROVE
2. Cardiac Cath - Emergency urgency → Should APPROVE quickly
3. Colonoscopy - Screening, age 55 → Should APPROVE
4. MRI Knee - Only 1 month pain → Should DENY (needs 3+ months)
5. Spinal Fusion - Complex case → May need REVIEW

**Goal:** Understand decision logic and timing

---

### **Exercise 2: Analyze Weekly Performance (10 min)**

1. Set date range to last 7 days
2. Review all 4 key metrics
3. Analyze status distribution
4. Identify top 3 procedures
5. Calculate cost savings
6. Document findings

**Goal:** Learn to use analytics for monitoring

---

### **Exercise 3: Provider Support Simulation (10 min)**

Role-play: Provider calls about denied MRI PA

1. Find PA in Recent Decisions
2. Review denial reason
3. Look up MRI guidelines
4. Identify what's missing
5. Explain to provider
6. Discuss appeal options

**Goal:** Practice real-world support scenario

---

## 📚 **Related Documentation**

- `docs/RTPA_IMPLEMENTATION_GUIDE.md` - Full RTPA implementation
- `docs/RTPA_EXECUTION_GUIDE.md` - Step-by-step execution
- `docs/CHAT_ASSISTANT_QUICK_START.md` - Using the chat interface
- `notebooks/define_rtpa_uc_tables_and_functions.ipynb` - Setup notebook

---

## 🎯 **Success Criteria**

**You've mastered the PA page when you can:**

✅ Submit PA requests with appropriate documentation  
✅ Interpret decision results and reasoning  
✅ Monitor key performance metrics  
✅ Use analytics to identify trends  
✅ Search and apply clinical guidelines  
✅ Review recent decisions for audit  
✅ Support providers with PA questions  
✅ Troubleshoot common issues

---

**Last Updated:** October 5, 2025  
**System:** Healthcare Payor AI - RTPA Feature  
**Page:** 🏥 Prior Authorization
