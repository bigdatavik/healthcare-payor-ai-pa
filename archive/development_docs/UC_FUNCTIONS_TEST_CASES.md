# UC Functions Test Cases for Streamlit App

**Catalog:** rtpa_catalog  
**Schema:** payor_pa  
**App URL:** http://localhost:8503

---

## 🎯 Test Cases for Main Chat Assistant

### **Test 1: Check Member Eligibility**

**Query:**
```
Check eligibility for member 1001 on October 15, 2024
```

**Expected Result:**
- ✅ Uses `check_pa_eligibility` function
- Returns: Member is eligible, PPO-001 plan, ACTIVE status
- Message: "Active coverage - eligible for services"

**Alternative Queries:**
```
Is member 1002 eligible for services today?
Check if member 1005 has active coverage
Verify eligibility for member 1010
```

---

### **Test 2: Get Clinical Guidelines**

**Query:**
```
What are the clinical guidelines for procedure code 73721?
```

**Expected Result:**
- ✅ Uses `get_clinical_guideline` function
- Returns: MRI Knee Authorization guideline
- Criteria: Documented knee pain >3 months, failed conservative treatment
- Auto-approval: YES

**Alternative Queries:**
```
Get approval criteria for CPT code 27447
Show me guidelines for procedure 72148
What are the requirements for procedure 70551?
```

**Available Procedure Codes:**
- `73721` - MRI Knee
- `27447` - Total Knee Replacement
- `72148` - MRI Lumbar Spine
- `70551` - MRI Brain
- `29881` - Knee Arthroscopy

---

### **Test 3: Find Similar PA Cases**

**Query:**
```
Show me similar prior authorization cases for procedure 73721
```

**Expected Result:**
- ✅ Uses `get_similar_pa_cases` function
- Returns: Past PA cases with same procedure code
- Shows: PA ID, decision (APPROVE/DENY), rationale, decision time

**Alternative Queries:**
```
Find similar PA cases for MRI procedures
What are approval rates for procedure 27447?
Show me historical cases for knee surgeries
```

---

### **Test 4: Get PA Analytics**

**Query:**
```
Get PA analytics for September 2024
```

**Expected Result:**
- ✅ Uses `get_pa_analytics` function
- Returns: Total PAs, approved count, denied count, pending
- Shows: Average decision time, auto-approval rate, cost savings

**Alternative Queries:**
```
Show me PA statistics for last month
What are the PA metrics from October 1 to October 15?
Get analytics for prior authorizations in 2024
```

---

### **Test 5: Submit PA Request**

**Query:**
```
Submit a new PA request for member 1001 and procedure 73721
```

**Expected Result:**
- ✅ Uses `submit_pa_request` function
- Returns: New PA ID (format: PA-1001-timestamp)
- Confirms: Request submitted successfully

**Alternative Queries:**
```
Create a PA request for member 1002 procedure 27447
Generate a new prior authorization for member 1005
Submit PA for member 1010 and procedure 72148
```

---

## 🏥 Test Cases for Prior Authorization Page

### **Test Case 1: Standard MRI Knee Approval**

**Form Inputs:**
```
Member ID: 1001
Provider ID: P001
Procedure Code: 73721
Diagnosis Code: M25.561
Clinical Notes: Patient has documented knee pain for 4 months. 
               Completed 8 weeks of physical therapy. 
               Failed NSAIDs treatment. 
               Clinical exam shows joint line tenderness.
Urgency: STANDARD
Service Date: 2024-10-20
```

**Expected Result:**
- ✅ Decision: APPROVED
- ✅ Tools Used:
  - UC Functions (Eligibility)
  - UC Functions (Clinical Guidelines)
  - UC Functions (Similar Cases)
  - Knowledge Assistant (Guidelines)
  - Genie (Similar Cases)
- ✅ Confidence: High (0.85+)
- ✅ Rationale: Meets medical necessity criteria

---

### **Test Case 2: Emergency MRI Brain**

**Form Inputs:**
```
Member ID: 1002
Provider ID: P002
Procedure Code: 70551
Diagnosis Code: G43.909
Clinical Notes: Patient presents with sudden severe headache, 
               worst headache of life. 
               Neurologic symptoms present.
Urgency: EMERGENCY
Service Date: 2024-10-07
```

**Expected Result:**
- ✅ Decision: APPROVED
- ✅ Auto-approved due to emergency status
- ✅ Rationale: Emergency care protocol
- ✅ Confidence: 1.0

---

### **Test Case 3: Total Knee Replacement**

**Form Inputs:**
```
Member ID: 1003
Provider ID: P003
Procedure Code: 27447
Diagnosis Code: M17.11
Clinical Notes: Severe osteoarthritis Grade 4. 
               Radiographic evidence of bone-on-bone contact. 
               Failed conservative treatment for 14 months including PT, 
               weight management, NSAIDs, and injections. 
               Significantly affecting daily activities.
Urgency: STANDARD
Service Date: 2024-11-01
```

**Expected Result:**
- ✅ Decision: APPROVED
- ✅ Meets all criteria for major surgery
- ✅ Conservative treatment documented
- ✅ Confidence: High

---

### **Test Case 4: MRI Lumbar Spine**

**Form Inputs:**
```
Member ID: 1005
Provider ID: P005
Procedure Code: 72148
Diagnosis Code: M54.16
Clinical Notes: Low back pain with radiculopathy for 8 weeks. 
               Completed physical therapy. 
               Positive straight leg raise test. 
               Considering epidural injection.
Urgency: STANDARD
Service Date: 2024-10-25
```

**Expected Result:**
- ✅ Decision: APPROVED
- ✅ Neurologic findings present
- ✅ Conservative treatment completed
- ✅ Confidence: High

---

### **Test Case 5: Knee Arthroscopy**

**Form Inputs:**
```
Member ID: 1010
Provider ID: P010
Procedure Code: 29881
Diagnosis Code: M23.205
Clinical Notes: MRI-confirmed meniscal tear. 
               Mechanical symptoms including locking and catching. 
               Failed 8 weeks conservative treatment. 
               Appropriate surgical candidate.
Urgency: STANDARD
Service Date: 2024-10-30
```

**Expected Result:**
- ✅ Decision: APPROVED
- ✅ MRI confirmation present
- ✅ Mechanical symptoms documented
- ✅ Confidence: High

---

## 📊 Expected Tool Usage Matrix

| Test Case | UC Functions (Eligibility) | UC Functions (Guidelines) | UC Functions (Similar Cases) | Knowledge Assistant | Genie |
|-----------|---------------------------|---------------------------|------------------------------|---------------------|-------|
| MRI Knee | ✅ | ✅ | ✅ | ✅ | ✅ |
| Emergency MRI | ✅ | ✅ | ✅ | ⚠️ (optional) | ⚠️ (optional) |
| Knee Replacement | ✅ | ✅ | ✅ | ✅ | ✅ |
| MRI Lumbar | ✅ | ✅ | ✅ | ✅ | ✅ |
| Arthroscopy | ✅ | ✅ | ✅ | ✅ | ✅ |

---

## 🔍 What to Look For

### **Success Indicators:**

1. **In Progress Bar:**
   - ✓ Step 1/4: Checking member eligibility
   - ✓ Step 2/4: Reviewing clinical guidelines
   - ✓ Step 3/4: Analyzing similar cases
   - ✓ Step 4/4: Generating decision

2. **In Results Card:**
   - Decision badge (APPROVED/DENIED/PENDING)
   - Confidence score
   - Detailed rationale
   - Reference guideline ID

3. **In Tools Used Section:**
   - ✅ UC Functions (Eligibility)
   - ✅ UC Functions (Clinical Guidelines)
   - ✅ UC Functions (Similar Cases)
   - ✅ Knowledge Assistant (Guidelines)
   - ✅ Genie (Similar Cases)

4. **In Decision Factors:**
   - ✅ Member eligibility check via UC Functions
   - ✅ Clinical guidelines analysis
   - ✅ Similar cases review
   - ✅ Conservative treatment documented

---

## 🐛 Troubleshooting

### **If UC Functions Don't Work:**

**Check:**
1. Config is set to `rtpa_catalog` and `payor_pa`
2. MCP server URL shows `rtpa_catalog` in terminal output
3. No error messages about "Missing parameter"

**Common Issues:**
- ❌ "Missing parameter value for input_member_id" → Parameter naming issue (should be fixed)
- ❌ "MCP server unavailable" → Check catalog/schema in config
- ❌ "TaskGroup error" → Permissions issue (you added these)

### **If You See Warnings:**

**Normal:**
- ⚠️ "Genie failed" - Genie may timeout occasionally
- ⚠️ "Knowledge Assistant failed" - KA may have connectivity issues

**Not Normal:**
- ❌ "UC Functions failed" - Should work now with rtpa_catalog
- ❌ All tools failing - Check app restart and config

---

## 📝 Quick Test Checklist

- [ ] Test Case 1: MRI Knee (Standard) - Should approve
- [ ] Test Case 2: Emergency MRI Brain - Should auto-approve
- [ ] Test Case 3: Total Knee Replacement - Should approve
- [ ] Test Case 4: MRI Lumbar Spine - Should approve
- [ ] Test Case 5: Knee Arthroscopy - Should approve
- [ ] Chat: Check eligibility query - Should return member status
- [ ] Chat: Get guidelines query - Should return criteria
- [ ] Chat: Similar cases query - Should return historical data
- [ ] Chat: PA analytics query - Should return metrics
- [ ] Verify all 5 UC Functions appear in "Tools Used"

---

## 🎯 Success Criteria

**All tests pass if:**
- ✅ All 5 PA submissions get APPROVED decisions
- ✅ UC Functions appear in "Tools Used" section
- ✅ No "Missing parameter" errors
- ✅ Chat queries return relevant data
- ✅ Confidence scores are > 0.7
- ✅ Decision rationales reference guidelines

---

**Ready to test!** Try these cases and let me know the results! 🚀



