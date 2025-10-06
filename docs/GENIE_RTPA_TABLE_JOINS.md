# 🔗 Genie Table Joins for RTPA Analytics

**Purpose:** This document shows all possible joins between RTPA tables and example queries Genie can answer.

**Schema:** `my_catalog.payor_pa`

---

## 📊 **RTPA Table Relationships**

```
┌─────────────────┐
│   pa_members    │
│  (30 members)   │
└────────┬────────┘
         │ member_id
         │
         ↓
┌─────────────────────────┐      ┌──────────────────┐
│  prior_authorizations   │      │  pa_providers    │
│     (50 PA records)     │←─────│  (20 providers)  │
└────────┬────────────────┘      └──────────────────┘
         │ procedure_code           provider_id
         │
         ↓
┌─────────────────────┐
│ clinical_guidelines │
│   (20 guidelines)   │
└─────────────────────┘

         ↓ pa_id
┌─────────────────────┐
│  pa_decision_log    │
│   (audit trail)     │
└─────────────────────┘
```

---

## 🔗 **Join Relationships**

### **1. prior_authorizations ↔ pa_members**
**Join Key:** `member_id`

**Purpose:** Link PA requests to member demographics and plan information

**Example Queries:**
```sql
-- Genie Query: "Show me PA approval rates by member plan type"
SELECT 
    m.plan_id,
    COUNT(*) as total_pas,
    SUM(CASE WHEN pa.decision = 'APPROVE' THEN 1 ELSE 0 END) as approved,
    ROUND(100.0 * SUM(CASE WHEN pa.decision = 'APPROVE' THEN 1 ELSE 0 END) / COUNT(*), 2) as approval_rate
FROM prior_authorizations pa
JOIN pa_members m ON pa.member_id = m.member_id
GROUP BY m.plan_id
```

**Natural Language Queries for Genie:**
- "Which plan types have the highest PA approval rates?"
- "Show me PAs for members with PPO plans"
- "How many PAs were submitted by members under age 50?"
- "Which members have multiple PA requests?"

---

### **2. prior_authorizations ↔ pa_providers**
**Join Key:** `provider_id`

**Purpose:** Analyze PA patterns by provider specialty, location, and performance

**Example Queries:**
```sql
-- Genie Query: "Show me PA approval rates by provider specialty"
SELECT 
    p.specialty,
    COUNT(*) as total_pas,
    AVG(pa.decision_time_seconds) as avg_decision_time,
    SUM(CASE WHEN pa.decision = 'APPROVE' THEN 1 ELSE 0 END) as approved
FROM prior_authorizations pa
JOIN pa_providers p ON pa.provider_id = p.provider_id
GROUP BY p.specialty
```

**Natural Language Queries for Genie:**
- "Which provider specialties submit the most PAs?"
- "Show me PA approval rates by provider location"
- "Which providers have the fastest PA decision times?"
- "Compare PA patterns between cardiology and orthopedic providers"

---

### **3. prior_authorizations ↔ clinical_guidelines**
**Join Key:** `procedure_code`

**Purpose:** Validate PA decisions against clinical guidelines and check compliance

**Example Queries:**
```sql
-- Genie Query: "Show me PA compliance with clinical guidelines"
SELECT 
    cg.guideline_name,
    cg.procedure_code,
    COUNT(*) as total_pas,
    SUM(CASE WHEN cg.auto_approve_eligible = TRUE AND pa.decision = 'APPROVE' THEN 1 ELSE 0 END) as compliant_approvals,
    AVG(pa.decision_time_seconds) as avg_decision_time
FROM prior_authorizations pa
JOIN clinical_guidelines cg ON pa.procedure_code = cg.procedure_code
GROUP BY cg.guideline_name, cg.procedure_code
```

**Natural Language Queries for Genie:**
- "Which procedures have clinical guidelines?"
- "Show me PAs that don't follow clinical guidelines"
- "What percentage of MRI PAs meet auto-approval criteria?"
- "Compare PA decisions against guideline requirements"

---

### **4. prior_authorizations ↔ pa_decision_log**
**Join Key:** `pa_id`

**Purpose:** Audit trail and decision history tracking

**Example Queries:**
```sql
-- Genie Query: "Show me PA decision audit trail"
SELECT 
    pa.pa_id,
    pa.member_id,
    pa.procedure_code,
    pa.decision,
    log.decision_timestamp,
    log.decision_maker,
    log.decision_notes
FROM prior_authorizations pa
LEFT JOIN pa_decision_log log ON pa.pa_id = log.pa_id
ORDER BY log.decision_timestamp DESC
```

**Natural Language Queries for Genie:**
- "Show me all PA decisions made today"
- "Which PAs were decided by AI vs manual review?"
- "Show me the audit trail for PA-001"
- "How many PAs were overturned on appeal?"

---

## 🎯 **Multi-Table Joins (3+ Tables)**

### **5. Member → PA → Provider (3-way join)**

**Purpose:** Complete PA context with member and provider information

**Example Query:**
```sql
-- Genie Query: "Show me PA requests with full member and provider details"
SELECT 
    m.first_name || ' ' || m.last_name as member_name,
    m.plan_id,
    pa.procedure_code,
    pa.procedure_description,
    p.provider_name,
    p.specialty,
    pa.decision,
    pa.decision_time_seconds
FROM prior_authorizations pa
JOIN pa_members m ON pa.member_id = m.member_id
JOIN pa_providers p ON pa.provider_id = p.provider_id
WHERE pa.requested_date >= CURRENT_DATE - INTERVAL 30 DAYS
```

**Natural Language Queries for Genie:**
- "Show me recent PAs with member and provider information"
- "Which PPO members have PAs from cardiology providers?"
- "Compare PA approval rates by member plan and provider specialty"

---

### **6. PA → Provider → Guidelines (3-way join)**

**Purpose:** Analyze provider compliance with clinical guidelines

**Example Query:**
```sql
-- Genie Query: "Which providers follow clinical guidelines most closely?"
SELECT 
    p.provider_name,
    p.specialty,
    COUNT(*) as total_pas,
    SUM(CASE WHEN cg.auto_approve_eligible = TRUE AND pa.decision = 'APPROVE' THEN 1 ELSE 0 END) as guideline_compliant,
    ROUND(100.0 * SUM(CASE WHEN cg.auto_approve_eligible = TRUE AND pa.decision = 'APPROVE' THEN 1 ELSE 0 END) / COUNT(*), 2) as compliance_rate
FROM prior_authorizations pa
JOIN pa_providers p ON pa.provider_id = p.provider_id
JOIN clinical_guidelines cg ON pa.procedure_code = cg.procedure_code
GROUP BY p.provider_name, p.specialty
ORDER BY compliance_rate DESC
```

**Natural Language Queries for Genie:**
- "Which providers have the highest guideline compliance?"
- "Show me providers who submit PAs that don't meet guidelines"
- "Compare guideline compliance by provider specialty"

---

### **7. Member → PA → Guidelines (3-way join)**

**Purpose:** Analyze member PA patterns against clinical appropriateness

**Example Query:**
```sql
-- Genie Query: "Show me members with multiple PAs for the same procedure"
SELECT 
    m.first_name || ' ' || m.last_name as member_name,
    m.plan_id,
    pa.procedure_code,
    cg.guideline_name,
    COUNT(*) as pa_count,
    SUM(CASE WHEN pa.decision = 'APPROVE' THEN 1 ELSE 0 END) as approved_count
FROM prior_authorizations pa
JOIN pa_members m ON pa.member_id = m.member_id
JOIN clinical_guidelines cg ON pa.procedure_code = cg.procedure_code
GROUP BY m.first_name, m.last_name, m.plan_id, pa.procedure_code, cg.guideline_name
HAVING COUNT(*) > 1
```

**Natural Language Queries for Genie:**
- "Which members have repeat PA requests for the same procedure?"
- "Show me members whose PAs don't meet clinical guidelines"
- "Compare PA patterns for HMO vs PPO members"

---

### **8. Full Join (All 5 Tables)**

**Purpose:** Complete PA analytics with all context

**Example Query:**
```sql
-- Genie Query: "Show me complete PA analysis with all details"
SELECT 
    m.first_name || ' ' || m.last_name as member_name,
    m.plan_id,
    p.provider_name,
    p.specialty,
    pa.procedure_code,
    pa.procedure_description,
    cg.guideline_name,
    cg.auto_approve_eligible,
    pa.decision,
    pa.decision_time_seconds,
    log.decision_maker,
    log.decision_timestamp
FROM prior_authorizations pa
JOIN pa_members m ON pa.member_id = m.member_id
JOIN pa_providers p ON pa.provider_id = p.provider_id
JOIN clinical_guidelines cg ON pa.procedure_code = cg.procedure_code
LEFT JOIN pa_decision_log log ON pa.pa_id = log.pa_id
WHERE pa.requested_date >= CURRENT_DATE - INTERVAL 7 DAYS
ORDER BY pa.requested_date DESC
```

**Natural Language Queries for Genie:**
- "Show me all PA details for the last week"
- "Give me a complete analysis of denied PAs with all context"
- "Show me emergency PAs with member, provider, and guideline information"

---

## 🚀 **Advanced Analytics Queries**

### **9. Cohort Analysis**

```
"Compare PA approval rates for members under 40 vs over 60"
"Show PA patterns for members with chronic conditions"
"Which age groups have the most denied PAs?"
```

### **10. Time-Series Analysis**

```
"Show PA volume trends by week for the last 3 months"
"Compare PA decision times this month vs last month"
"Show seasonal patterns in PA submissions"
```

### **11. Geographic Analysis**

```
"Show PA approval rates by provider state"
"Which cities have the highest PA volumes?"
"Compare PA patterns between urban and rural providers"
```

### **12. Cost Analysis**

```
"Calculate cost savings from auto-approved PAs"
"Show PA processing costs by provider specialty"
"Compare manual review costs vs AI decision costs"
```

---

## 📊 **Key Metrics Genie Can Calculate**

### **Approval Metrics:**
- Overall approval rate
- Approval rate by procedure type
- Approval rate by provider specialty
- Approval rate by member plan type
- Approval rate by urgency level

### **Performance Metrics:**
- Average decision time
- Decision time by procedure type
- Decision time by urgency
- Auto-approval rate
- Manual review rate

### **Volume Metrics:**
- PAs per day/week/month
- PAs by procedure type
- PAs by provider
- PAs by member plan

### **Compliance Metrics:**
- Guideline compliance rate
- Auto-approval eligibility rate
- Denial reasons distribution
- Appeal success rate

---

## 💡 **Pro Tips for Genie Queries**

### **1. Be Specific About Time Ranges**
✅ "Show me PAs from the last 30 days"  
❌ "Show me all PAs" (may be slow)

### **2. Use Table Names When Ambiguous**
✅ "Show me providers from pa_providers table"  
❌ "Show me providers" (could be ambiguous)

### **3. Start Simple, Then Add Complexity**
1. "How many PAs are there?"
2. "Show me PA approval rates"
3. "Show me PA approval rates by provider specialty"
4. "Show me PA approval rates by provider specialty and member plan"

### **4. Use Filters to Improve Performance**
✅ "Show me denied PAs from last month"  
❌ "Show me all denied PAs" (slower)

---

## 🎯 **Top 20 Genie Queries to Test**

### **Basic Queries (1-5):**
1. "How many PAs are in the system?"
2. "What's the overall PA approval rate?"
3. "Show me all procedure types"
4. "How many providers are in the system?"
5. "Show me all member plans"

### **Intermediate Queries (6-10):**
6. "Show me PA approval rates by procedure type"
7. "Which providers submit the most PAs?"
8. "What's the average PA decision time?"
9. "Show me denied PAs with reasons"
10. "Which procedures have clinical guidelines?"

### **Advanced Queries (11-15):**
11. "Compare PA approval rates between HMO and PPO members"
12. "Show me providers with the highest guideline compliance"
13. "Which members have multiple PA requests?"
14. "Show me PA volume trends by week"
15. "Compare emergency vs standard PA decision times"

### **Expert Queries (16-20):**
16. "Show me complete PA analysis with member, provider, and guideline details"
17. "Which provider specialties have the longest decision times?"
18. "Calculate cost savings from auto-approved PAs"
19. "Show me PAs that don't meet clinical guidelines"
20. "Compare PA patterns for members under 40 vs over 60"

---

## 📚 **Next Steps**

1. ✅ Add `my_catalog.payor_pa` schema to your Genie space
2. ✅ Test the Top 20 queries above
3. ✅ Document your team's most common queries
4. ✅ Add "Ask Genie" section to RTPA Streamlit app
5. ✅ Train users on effective query patterns

---

**Last Updated:** October 5, 2025  
**Schema:** `my_catalog.payor_pa`  
**Tables:** 5 (pa_members, pa_providers, prior_authorizations, clinical_guidelines, pa_decision_log)
