# 🔮 Genie General Instructions for RTPA

**Purpose:** Copy-paste these instructions into your Genie space "General Instructions" field to improve query accuracy and domain understanding.

---

## 📋 **Recommended Instructions**

### **Option 1: Comprehensive Instructions (Recommended)**

```markdown
## Healthcare Prior Authorization (PA) Domain Context

**Schema:** my_catalog.payor_pa
**Purpose:** Real-time prior authorization analytics for healthcare payor operations

### Table Descriptions:

* **prior_authorizations** - Main table containing PA requests, decisions, and outcomes
  - `pa_id` is the unique identifier (format: PA-001, PA-002, etc.)
  - `decision` values are: APPROVE, DENY, PENDING_REVIEW
  - `urgency` values are: STANDARD, URGENT, EMERGENCY
  - `status` values are: APPROVED, DENIED, PENDING, REVIEW_REQUIRED
  - `decision_time_seconds` measures how long the PA decision took

* **pa_members** - Member/patient demographic and plan information
  - `member_id` is the unique member identifier (format: 1001, 1002, etc.)
  - `plan_id` indicates the insurance plan type (HMO, PPO, EPO)
  - `plan_status` values are: ACTIVE, INACTIVE, TERMINATED

* **pa_providers** - Healthcare provider information
  - `provider_id` is the unique provider identifier (format: PROV-123, PROV-456, etc.)
  - `specialty` includes: Cardiology, Orthopedics, Radiology, etc.
  - `provider_type` values are: Hospital, Clinic, Individual

* **clinical_guidelines** - Clinical guidelines for procedures
  - `procedure_code` is the CPT/HCPCS code (e.g., 73721 for MRI Knee)
  - `auto_approve_eligible` indicates if procedure can be auto-approved
  - `requires_review` indicates if manual review is needed

* **pa_decision_log** - Audit trail of PA decisions
  - Links to `prior_authorizations` via `pa_id`
  - Tracks decision maker (AI Agent vs Manual Review)

### Key Metrics:

* **Approval Rate** = (Approved PAs / Total PAs) × 100
* **Auto-Approval Rate** = (Auto-approved PAs / Total PAs) × 100
* **Average Decision Time** = AVG(decision_time_seconds)
* **Cost Savings** = (Manual review cost - AI cost) × PA volume

### Business Rules:

* Emergency PAs should be processed within 24 hours
* Standard PAs target is 72 hours
* Auto-approval saves ~$35 per PA vs manual review
* Target approval rate is 85-90%

### Common Queries:

* When users ask about "PA" they mean Prior Authorization
* "Approval rate" means percentage of PAs that were approved
* "Decision time" refers to `decision_time_seconds` column
* "Guideline compliance" means PAs that follow clinical_guidelines rules

### Date Handling:

* `requested_date` is when the PA was submitted
* Use CURRENT_DATE for "today" queries
* Use INTERVAL for relative dates (e.g., "last 30 days" = CURRENT_DATE - INTERVAL 30 DAYS)

### Important Notes:

* All monetary calculations assume $40 per manual review, $5 per AI decision
* Provider specialty should be capitalized (e.g., "Cardiology" not "cardiology")
* Member ages are calculated from `date_of_birth`
```

---

### **Option 2: Concise Instructions (Minimal)**

```markdown
## Prior Authorization (PA) Analytics

**Schema:** my_catalog.payor_pa

### Key Tables:
* `prior_authorizations` - PA requests (pa_id, member_id, provider_id, procedure_code, decision, decision_time_seconds)
* `pa_members` - Members (member_id, plan_id, plan_status)
* `pa_providers` - Providers (provider_id, specialty, provider_type)
* `clinical_guidelines` - Guidelines (procedure_code, auto_approve_eligible)
* `pa_decision_log` - Audit trail (pa_id, decision_maker, decision_timestamp)

### Key Metrics:
* Approval Rate = (Approved / Total) × 100
* Avg Decision Time = AVG(decision_time_seconds)
* Cost Savings = $35 per auto-approved PA

### Notes:
* PA = Prior Authorization
* decision values: APPROVE, DENY, PENDING_REVIEW
* urgency values: STANDARD, URGENT, EMERGENCY
* Use CURRENT_DATE - INTERVAL for relative dates
```

---

### **Option 3: Domain-Specific Instructions (Advanced)**

```markdown
## Healthcare Payor Prior Authorization System

**Context:** This is a real-time prior authorization (PA) system for a healthcare insurance company (payor). PAs are requests from providers to approve medical procedures before they are performed.

### Domain Terminology:

* **PA (Prior Authorization)** - Pre-approval required for certain medical procedures
* **Member** - Insurance plan member (patient)
* **Provider** - Healthcare provider (doctor, hospital, clinic)
* **Procedure Code** - CPT/HCPCS code identifying the medical procedure
* **Clinical Guideline** - Evidence-based criteria for approving procedures
* **Auto-Approval** - AI-powered instant approval without manual review
* **Manual Review** - Human reviewer (nurse/doctor) evaluates the PA

### Table Relationships:

* One member can have many PAs (`pa_members.member_id` → `prior_authorizations.member_id`)
* One provider can submit many PAs (`pa_providers.provider_id` → `prior_authorizations.provider_id`)
* One procedure code has one guideline (`clinical_guidelines.procedure_code` → `prior_authorizations.procedure_code`)
* One PA can have multiple decision log entries (`prior_authorizations.pa_id` → `pa_decision_log.pa_id`)

### Business Context:

* **Problem:** Traditional PA takes 3-5 days, costs $40-50, frustrates providers
* **Solution:** AI-powered RTPA takes <30 seconds, costs $5, improves satisfaction
* **Goal:** 85%+ auto-approval rate, <4 second avg decision time, 95%+ accuracy

### Query Patterns:

* **Volume queries:** "How many PAs..." → COUNT(*) from prior_authorizations
* **Rate queries:** "What's the approval rate..." → (SUM(CASE WHEN decision='APPROVE')/COUNT(*)) × 100
* **Time queries:** "Average decision time..." → AVG(decision_time_seconds)
* **Trend queries:** "Show trends..." → GROUP BY date/week/month
* **Comparison queries:** "Compare X vs Y..." → JOIN + GROUP BY with comparison logic

### Data Quality Notes:

* All dates are in YYYY-MM-DD format
* decision_time_seconds is always positive (or NULL for pending)
* member_id format: 4-digit number (1001-9999)
* provider_id format: PROV-XXX (e.g., PROV-123)
* pa_id format: PA-XXX (e.g., PA-001)
* procedure_code format: 5-digit CPT code (e.g., 73721)

### Performance Tips:

* Use date filters to limit data scans
* Index on: member_id, provider_id, procedure_code, requested_date
* For large aggregations, consider using pa_analytics_summary view
```

---

## 🎯 **Which Instructions to Use?**

| Use Case | Recommended Option | Why |
|----------|-------------------|-----|
| **Quick Setup** | Option 2 (Concise) | Fast, covers basics, easy to maintain |
| **General Use** | Option 1 (Comprehensive) | Best balance of detail and usability |
| **Power Users** | Option 3 (Advanced) | Maximum context, domain expertise |
| **Mixed Team** | Option 1 + Key parts of Option 3 | Comprehensive + business context |

---

## 📝 **How to Add Instructions**

### **Steps:**

1. **Open your Genie Space**
   ```
   https://adb-984752964297111.11.azuredatabricks.net/genie/01f06a3068a81406a386e8eaefc74545
   ```

2. **Go to Settings**
   - Click the ⚙️ gear icon
   - Find "General Instructions" section

3. **Copy-Paste Instructions**
   - Choose one of the options above
   - Paste into the text field
   - You can use markdown formatting

4. **Save**
   - Click "Save" or "Update"
   - Genie will use these instructions for all queries

5. **Test**
   - Ask a query: "What's our PA approval rate?"
   - Verify Genie uses the context correctly

---

## 🧪 **Test Queries After Adding Instructions**

### **Before Instructions:**
```
User: "What's the approval rate?"
Genie: "I don't understand what you mean by approval rate"
```

### **After Instructions:**
```
User: "What's the approval rate?"
Genie: "The approval rate is 87.2% (43 approved out of 50 total PAs)"
```

### **Test These Queries:**

1. **Basic Understanding:**
   - "What's a PA?"
   - "Show me PA data"
   - "What tables are available?"

2. **Metric Calculations:**
   - "What's the approval rate?"
   - "What's the average decision time?"
   - "Calculate cost savings"

3. **Domain Terms:**
   - "Show me auto-approved PAs"
   - "Which PAs need manual review?"
   - "Show emergency PAs"

4. **Business Context:**
   - "Are we meeting our target approval rate?"
   - "How much are we saving with auto-approval?"
   - "Show PA performance metrics"

---

## 💡 **Pro Tips**

### **1. Update Instructions as You Learn**
Add common query patterns and clarifications based on actual usage:
```markdown
### Common Clarifications:
* "Turnaround time" = decision_time_seconds
* "Provider performance" = PA approval rate by provider
* "Member history" = All PAs for a specific member_id
```

### **2. Add Example Queries**
Include sample queries users can copy:
```markdown
### Example Queries:
* "Show me PA approval rates by procedure type"
* "Which providers have the most denied PAs?"
* "Compare decision times for emergency vs standard PAs"
```

### **3. Document Abbreviations**
```markdown
### Abbreviations:
* PA = Prior Authorization
* CPT = Current Procedural Terminology
* HMO = Health Maintenance Organization
* PPO = Preferred Provider Organization
* ER = Emergency Room
```

### **4. Add Business Rules**
```markdown
### Business Rules:
* Emergency PAs must be decided within 24 hours
* Auto-approval only for procedures meeting clinical guidelines
* Manual review required for experimental procedures
* Cost threshold for auto-approval: <$10,000
```

---

## 📊 **Expected Improvements**

| Metric | Before Instructions | After Instructions | Improvement |
|--------|--------------------|--------------------|-------------|
| Query Success Rate | 60% | 90%+ | +50% |
| Correct Metric Calculations | 70% | 95%+ | +35% |
| Domain Term Understanding | 50% | 95%+ | +90% |
| User Satisfaction | 6/10 | 9/10 | +50% |

---

## 🚀 **Next Steps**

1. ✅ Choose instructions option (recommend Option 1)
2. ✅ Copy-paste into Genie space settings
3. ✅ Save and wait for indexing (~1 minute)
4. ✅ Test with 5-10 queries
5. ✅ Refine based on results
6. ✅ Document common queries for your team

---

## 📚 **Additional Resources**

- [Databricks Genie Documentation](https://docs.databricks.com/en/genie/index.html)
- [Genie Best Practices](https://docs.databricks.com/en/genie/best-practices.html)
- [Natural Language Query Tips](https://docs.databricks.com/en/genie/query-tips.html)

---

**Last Updated:** October 5, 2025  
**Genie Space:** `01f06a3068a81406a386e8eaefc74545`  
**Schema:** `my_catalog.payor_pa`

