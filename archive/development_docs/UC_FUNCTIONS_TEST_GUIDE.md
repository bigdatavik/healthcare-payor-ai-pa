# UC Functions Test Guide
## Complete Testing Guide for All 8 Unity Catalog Functions

**Catalog:** `rtpa_catalog`  
**Schema:** `payor_pa`  
**MCP Endpoint:** https://adb-984752964297111.11.azuredatabricks.net/api/2.0/mcp/functions/rtpa_catalog/payor_pa

---

## 📋 Overview

This guide provides comprehensive test cases for all 8 UC Functions in the Healthcare Payor AI System. These functions are accessible via:
- **Main Chat Interface** - AI agent automatically calls functions based on natural language queries
- **Direct MCP Calls** - Python scripts can call functions directly via the MCP client
- **SQL Queries** - Functions can be called directly in Databricks SQL

---

## 🔧 Function Categories

### **Category 1: Data Lookup Functions** (For Main App Compatibility)
These functions were added to support the main chat interface's LangChain tools:

1. `lookup_member` - Get member information by ID
2. `lookup_claims` - Get prior authorization claims by member ID
3. `lookup_providers` - Find providers by specialty

### **Category 2: Prior Authorization Functions** (Core PA Workflow)
These functions support the end-to-end PA workflow:

4. `check_pa_eligibility` - Validate member eligibility for a procedure
5. `get_similar_pa_cases` - Find similar past PA cases for reference
6. `get_clinical_guideline` - Retrieve clinical guidelines for a procedure
7. `get_pa_analytics` - Get PA statistics and analytics
8. `submit_pa_request` - Submit a new prior authorization request

---

## 🧪 Test Cases

### **1. lookup_member**

**Purpose:** Retrieve member demographic and plan information

**Function Signature:**
```sql
rtpa_catalog.payor_pa.lookup_member(input_id STRING)
```

**Returns:** member_id, first_name, last_name, date_of_birth, plan_id, plan_status, plan_effective_date, plan_termination_date

**Test Queries (Natural Language):**
```
Check eligibility for member 1001
Show me information for member 1002
Get member details for ID 1003
Who is member 1010?
```

**Direct SQL Test:**
```sql
SELECT * FROM rtpa_catalog.payor_pa.lookup_member('1001');
```

**Expected Result:**
- Returns 1 row with member 1001's information (John Doe, PPO-001, ACTIVE)

**Test Members:**
- `1001` - John Doe (PPO-001, ACTIVE)
- `1002` - Jane Smith (HMO-001, ACTIVE)
- `1003` - Robert Johnson (PPO-002, ACTIVE)
- `1010` - Jennifer Taylor (PPO-001, ACTIVE)

---

### **2. lookup_claims**

**Purpose:** Retrieve prior authorization claims history for a member

**Function Signature:**
```sql
rtpa_catalog.payor_pa.lookup_claims(input_id STRING)
```

**Returns:** pa_id, member_id, procedure_code, procedure_description, diagnosis_codes, requested_date, decision, urgency

**Limit:** Returns up to 10 most recent claims (uses QUALIFY ROW_NUMBER)

**Test Queries (Natural Language):**
```
Show me recent claims for member 1002
What prior authorizations does member 1001 have?
Get PA history for member 1003
Show claims for member 1005
```

**Direct SQL Test:**
```sql
SELECT * FROM rtpa_catalog.payor_pa.lookup_claims('1001');
```

**Expected Result:**
- Returns up to 10 most recent PA claims for the member
- Ordered by requested_date DESC

**Test Members with Claims:**
- `1001` - Has multiple PA requests
- `1002` - Has PA history
- `1003` - Has PA records

---

### **3. lookup_providers**

**Purpose:** Find providers by specialty

**Function Signature:**
```sql
rtpa_catalog.payor_pa.lookup_providers(specialty_filter STRING)
```

**Returns:** provider_id, provider_name, specialty, network_status, npi

**Limit:** Returns up to 20 providers (uses QUALIFY ROW_NUMBER)

**Test Queries (Natural Language):**
```
Find orthopedic surgery providers
Show me cardiologists in network
Get radiology providers
List all providers (use empty string '')
Find neurology specialists
```

**Direct SQL Test:**
```sql
-- Find Orthopedic Surgery providers
SELECT * FROM rtpa_catalog.payor_pa.lookup_providers('Orthopedic Surgery');

-- Find all providers (empty string)
SELECT * FROM rtpa_catalog.payor_pa.lookup_providers('');
```

**Expected Result:**
- Returns up to 20 providers matching the specialty
- If specialty_filter is empty string, returns all providers (up to 20)
- Ordered alphabetically by provider_name

**Test Specialties:**
- `Orthopedic Surgery` - Dr. John Smith, Dr. Sarah Johnson
- `Cardiology` - Dr. Robert Lee, Dr. Mary Brown
- `Radiology` - Dr. David Kim, Dr. Jennifer Park
- `Neurology` - Dr. Lisa Chen
- `Wound Care` - Dr. James Wilson
- `''` (empty) - All providers

---

### **4. check_pa_eligibility**

**Purpose:** Validate if a member is eligible for a specific procedure

**Function Signature:**
```sql
rtpa_catalog.payor_pa.check_pa_eligibility(
    input_member_id STRING,
    input_service_date DATE,
    input_procedure_code STRING
)
```

**Returns:** member_id, plan_status, procedure_code, is_eligible, eligibility_reason

**Test Queries (Natural Language):**
```
Check if member 1001 is eligible for procedure code 27447
Is member 1003 eligible for an MRI knee procedure 73721 on 2024-11-15?
Verify eligibility for member 1002, procedure 29881, service date 2024-11-20
Can member 1005 get procedure 97597 approved?
```

**Direct SQL Test:**
```sql
SELECT * FROM rtpa_catalog.payor_pa.check_pa_eligibility(
    '1001',
    '2024-11-15',
    '27447'
);
```

**Expected Result:**
- Returns eligibility status (TRUE/FALSE)
- Provides eligibility_reason explaining the decision
- Checks: member exists, plan is ACTIVE, service date is valid

**Test Scenarios:**
- **Valid:** member_id='1001', service_date='2024-11-15', procedure_code='27447'
- **Valid:** member_id='1002', service_date='2024-11-20', procedure_code='73721'
- **Invalid:** Non-existent member should return is_eligible=FALSE

**Test Procedure Codes:**
- `27447` - Total Knee Arthroplasty
- `73721` - MRI Knee without contrast
- `29881` - Knee Arthroscopy
- `97597` - Wound Debridement

---

### **5. get_similar_pa_cases**

**Purpose:** Find similar past PA cases for reference and decision support

**Function Signature:**
```sql
rtpa_catalog.payor_pa.get_similar_pa_cases(
    input_procedure_code STRING,
    limit_count INT
)
```

**Returns:** pa_id, decision, decision_reason, decision_time_seconds, similarity_score

**Limit:** Returns up to 10 most recent similar cases (limit_count parameter is ignored due to SQL TVF limitations)

**Test Queries (Natural Language):**
```
Show me similar past PA cases for procedure 27447
Find similar prior authorization cases for MRI knee procedure 73721
What were past decisions for procedure 29881?
Get historical PA cases for procedure 97597
```

**Direct SQL Test:**
```sql
SELECT * FROM rtpa_catalog.payor_pa.get_similar_pa_cases('27447', 10);
SELECT * FROM rtpa_catalog.payor_pa.get_similar_pa_cases('73721', 5);
```

**Expected Result:**
- Returns up to 10 most recent PA cases with the same procedure_code
- Only includes cases with status IN ('APPROVED', 'REVIEW_REQUIRED')
- Only includes cases where decision IS NOT NULL
- Ordered by requested_date DESC
- similarity_score is always 1.0 (exact procedure match)

**Test Procedure Codes:**
- `27447` - Should return multiple similar cases
- `73721` - Should return MRI knee cases
- `29881` - Should return arthroscopy cases

---

### **6. get_clinical_guideline**

**Purpose:** Retrieve clinical guidelines and authorization criteria for a procedure

**Function Signature:**
```sql
rtpa_catalog.payor_pa.get_clinical_guideline(input_procedure_code STRING)
```

**Returns:** guideline_id, guideline_name, criteria_text, requires_review, auto_approve_eligible, review_timeframe_days

**Test Queries (Natural Language):**
```
What are the clinical guidelines for procedure 27447?
Show me the authorization criteria for MRI knee procedure 73721
Get guidelines for knee arthroscopy 29881
What are the requirements for procedure 97597?
```

**Direct SQL Test:**
```sql
SELECT * FROM rtpa_catalog.payor_pa.get_clinical_guideline('27447');
SELECT * FROM rtpa_catalog.payor_pa.get_clinical_guideline('73721');
```

**Expected Result:**
- Returns 1 row with guideline details for the procedure
- Includes criteria_text with specific requirements
- Shows if auto-approval is eligible
- Indicates review timeframe if manual review is required

**Test Procedure Codes:**
- `27447` - Total Knee Arthroplasty (requires review, 5 days)
- `73721` - MRI Knee (auto-approve eligible if criteria met, 2 days)
- `29881` - Knee Arthroscopy (auto-approve eligible, 1 day)
- `97597` - Wound Debridement (auto-approve eligible, 1 day)

**Expected Guidelines:**
- **27447:** Requires X-rays, failed conservative treatment, BMI check
- **73721:** Requires knee pain >3 months, failed PT/NSAIDs, clinical exam
- **29881:** Requires documented knee injury, failed conservative treatment
- **97597:** Requires wound size >2cm, infection present, failed standard care

---

### **7. get_pa_analytics**

**Purpose:** Get prior authorization statistics and analytics for a date range

**Function Signature:**
```sql
rtpa_catalog.payor_pa.get_pa_analytics(
    input_start_date DATE,
    input_end_date DATE
)
```

**Returns:** metric_name, metric_value, metric_description

**Test Queries (Natural Language):**
```
Show me PA analytics from October 1 to November 30, 2024
What are the prior authorization statistics for 2024-10-01 to 2024-11-30?
Get PA metrics for the last quarter
Show approval rates for October through November 2024
```

**Direct SQL Test:**
```sql
SELECT * FROM rtpa_catalog.payor_pa.get_pa_analytics(
    '2024-10-01',
    '2024-11-30'
);
```

**Expected Result:**
Returns multiple rows with metrics including:
- `total_requests` - Total PA requests in date range
- `approved_count` - Number of approved requests
- `denied_count` - Number of denied requests
- `pending_count` - Number of pending requests
- `approval_rate` - Percentage of approved requests
- `avg_decision_time` - Average decision time in seconds
- `routine_count` - Number of routine urgency requests
- `urgent_count` - Number of urgent requests
- `emergency_count` - Number of emergency requests

**Test Date Ranges:**
- `2024-10-01` to `2024-11-30` - Should return full analytics
- `2024-11-01` to `2024-11-15` - Should return partial month
- `2024-01-01` to `2024-12-31` - Should return full year

---

### **8. submit_pa_request**

**Purpose:** Submit a new prior authorization request

**Function Signature:**
```sql
rtpa_catalog.payor_pa.submit_pa_request(
    input_member_id STRING,
    input_provider_id STRING,
    input_procedure_code STRING,
    input_diagnosis_codes STRING,
    input_clinical_notes STRING,
    input_urgency STRING
)
```

**Returns:** pa_id, status, message

**Test Queries (Natural Language):**
```
Submit a PA request for member 1001, procedure 27447, diagnosis M17.11, urgency ROUTINE
Create a new PA for member 1002, provider PROV-123, procedure 73721, diagnosis M25.561
Submit urgent PA for member 1003, procedure 29881, diagnosis S83.511A
```

**Direct SQL Test:**
```sql
SELECT * FROM rtpa_catalog.payor_pa.submit_pa_request(
    '1001',
    'PROV-123',
    '27447',
    'M17.11',
    'Patient has severe knee pain, failed conservative treatment',
    'ROUTINE'
);
```

**Expected Result:**
- Returns a new pa_id (format: PA-YYYYMMDD-XXXX)
- status = 'SUBMITTED'
- message = 'PA request submitted successfully'
- New record is inserted into prior_authorizations table

**Test Scenarios:**

**Scenario 1: Routine Knee Replacement**
```sql
SELECT * FROM rtpa_catalog.payor_pa.submit_pa_request(
    '1001',
    'PROV-123',
    '27447',
    'M17.11',
    'Severe osteoarthritis, failed PT and medications, X-rays show bone-on-bone',
    'ROUTINE'
);
```

**Scenario 2: Urgent MRI**
```sql
SELECT * FROM rtpa_catalog.payor_pa.submit_pa_request(
    '1002',
    'PROV-129',
    '73721',
    'M25.561',
    'Acute knee pain after fall, suspected meniscus tear',
    'URGENT'
);
```

**Scenario 3: Emergency Wound Care**
```sql
SELECT * FROM rtpa_catalog.payor_pa.submit_pa_request(
    '1005',
    'PROV-127',
    '97597',
    'L03.115',
    'Infected diabetic foot ulcer, 4cm diameter, requires immediate debridement',
    'EMERGENCY'
);
```

**Test Parameters:**
- **member_id:** Use valid member IDs (1001-1030)
- **provider_id:** Use valid provider IDs (PROV-123 to PROV-142)
- **procedure_code:** 27447, 73721, 29881, 97597, etc.
- **diagnosis_codes:** ICD-10 codes (M17.11, M25.561, S83.511A, L03.115, etc.)
- **urgency:** ROUTINE, URGENT, EMERGENCY

---

## 🎯 Complete Test Workflow

### **End-to-End PA Workflow Test**

Test all functions in sequence to simulate a complete PA workflow:

```
1. Check member eligibility for member 1001
   → "Check if member 1001 is eligible for procedure 27447"

2. Find an appropriate provider
   → "Find orthopedic surgery providers"

3. Get clinical guidelines
   → "What are the clinical guidelines for procedure 27447?"

4. Check similar past cases
   → "Show me similar past PA cases for procedure 27447"

5. Submit the PA request
   → "Submit a PA request for member 1001, procedure 27447, diagnosis M17.11, urgency ROUTINE"

6. View PA analytics
   → "Show me PA analytics from October 1 to November 30, 2024"
```

---

## 📊 Test Data Reference

### **Sample Members**
- `1001` - John Doe (PPO-001, ACTIVE)
- `1002` - Jane Smith (HMO-001, ACTIVE)
- `1003` - Robert Johnson (PPO-002, ACTIVE)
- `1005` - Michael Brown (HMO-002, ACTIVE)
- `1010` - Jennifer Taylor (PPO-001, ACTIVE)

### **Sample Providers**
- `PROV-123` - Dr. John Smith (Orthopedic Surgery, IN_NETWORK)
- `PROV-124` - Dr. Sarah Johnson (Orthopedic Surgery, IN_NETWORK)
- `PROV-125` - Dr. Robert Lee (Cardiology, IN_NETWORK)
- `PROV-127` - Dr. James Wilson (Wound Care, IN_NETWORK)
- `PROV-129` - Dr. David Kim (Radiology, IN_NETWORK)

### **Sample Procedure Codes**
- `27447` - Total Knee Arthroplasty (Knee Replacement)
- `73721` - MRI Knee without contrast
- `29881` - Knee Arthroscopy with meniscectomy
- `97597` - Wound Debridement (first 20 sq cm)

### **Sample Diagnosis Codes (ICD-10)**
- `M17.11` - Unilateral primary osteoarthritis, right knee
- `M25.561` - Pain in right knee
- `S83.511A` - Sprain of anterior cruciate ligament of right knee, initial encounter
- `L03.115` - Cellulitis of right lower limb

### **Urgency Levels**
- `ROUTINE` - Standard processing (5-7 business days)
- `URGENT` - Expedited processing (24-48 hours)
- `EMERGENCY` - Immediate processing (<24 hours)

---

## 🔍 Testing via Different Interfaces

### **1. Main Chat Interface (Natural Language)**
Navigate to the main chat page and type queries like:
```
Check eligibility for member 1001
Show me similar cases for procedure 27447
What are the guidelines for MRI knee?
```

The AI agent will automatically:
- Parse your natural language query
- Identify the appropriate UC Function to call
- Call the function via MCP
- Format and display the results

### **2. Python Script (Direct MCP)**
```python
from mcp_uc_functions_client import get_uc_functions_mcp_client

# Initialize client
uc_client = get_uc_functions_mcp_client()

# Call function
result = uc_client.call_function(
    "check_pa_eligibility",
    member_id="1001",
    service_date="2024-11-15",
    procedure_code="27447"
)

print(result)
```

### **3. Databricks SQL**
In a Databricks notebook or SQL editor:
```sql
-- Direct function call
SELECT * FROM rtpa_catalog.payor_pa.lookup_member('1001');

-- Join with other tables
SELECT 
    m.member_id,
    m.first_name,
    m.last_name,
    c.*
FROM rtpa_catalog.payor_pa.lookup_member('1001') m
CROSS JOIN rtpa_catalog.payor_pa.lookup_claims('1001') c;
```

---

## ✅ Success Criteria

For each function test, verify:

1. **Function executes without errors**
   - No MCP connection errors
   - No SQL execution errors
   - No parameter validation errors

2. **Returns expected data structure**
   - Correct column names
   - Correct data types
   - Expected number of rows

3. **Business logic is correct**
   - Eligibility checks work properly
   - Date filtering is accurate
   - Sorting/ordering is correct
   - Limits are enforced (QUALIFY ROW_NUMBER)

4. **Performance is acceptable**
   - Functions return results in <5 seconds
   - No timeout errors
   - MCP connection is stable

---

## 🐛 Troubleshooting

### **Common Issues:**

**Issue 1: "UC Functions MCP server unavailable"**
- **Cause:** MCP endpoint not responding
- **Fix:** Verify catalog/schema exists and MCP server is enabled
- **Check:** `config.py` has correct CATALOG_NAME and SCHEMA_NAME

**Issue 2: "Missing parameter value"**
- **Cause:** Function expects parameters with `input_` prefix
- **Fix:** Use `input_member_id`, `input_procedure_code`, etc.
- **Example:** `check_pa_eligibility(input_member_id='1001', ...)`

**Issue 3: "LIMIT not supported in SQL TVF"**
- **Cause:** SQL Table-Valued Functions don't support LIMIT clause
- **Fix:** Use `QUALIFY ROW_NUMBER() OVER (...) <= N` instead
- **Example:** See `lookup_claims` and `lookup_providers` functions

**Issue 4: "Column not found"**
- **Cause:** Function references column that doesn't exist in table
- **Fix:** Verify table schema matches function definition
- **Example:** `pa_providers` has `npi` not `phone` or `address`

---

## 📝 Notes

1. **Parameter Naming Convention:**
   - All function parameters use `input_` prefix
   - Example: `input_member_id`, `input_procedure_code`, `input_start_date`

2. **Result Limiting:**
   - Functions use `QUALIFY ROW_NUMBER()` instead of `LIMIT`
   - This is required for SQL Table-Valued Functions (TVFs)

3. **Date Handling:**
   - Dates should be in 'YYYY-MM-DD' format
   - Example: '2024-11-15'

4. **MCP Connection:**
   - Functions are accessed via MCP endpoint
   - Requires valid Databricks authentication
   - Uses profile: DEFAULT_azure

5. **Error Handling:**
   - Functions return empty result sets (not errors) when no data matches
   - Check result row count to determine if data was found

---

## 🎉 Summary

All 8 UC Functions are now working correctly via MCP! The functions support:
- ✅ Natural language queries in main chat
- ✅ Direct Python MCP calls
- ✅ Direct SQL queries in Databricks
- ✅ Proper parameter naming with `input_` prefix
- ✅ Result limiting with QUALIFY ROW_NUMBER
- ✅ Correct column names matching table schemas

**Next Steps:**
1. Test all functions using the queries above
2. Verify results match expected data
3. Test error scenarios (invalid IDs, dates, etc.)
4. Monitor performance and MCP connection stability
5. Document any additional edge cases discovered during testing



