# Prior Authorization Demo Examples

## 🎯 Test Scenarios for PA System

### **Scenario 1: Auto-Approved MRI Knee**
**Use Case:** Standard diagnostic imaging that meets criteria

**Test Data:**
- Member ID: `1001`
- Provider ID: `PROV-123` (Dr. John Smith - Orthopedic Surgery)
- Procedure Code: `73721` (MRI Knee without contrast)
- Diagnosis Code: `M25.561` (Pain in right knee)
- Urgency: `STANDARD`
- Clinical Notes: "Patient presents with chronic right knee pain for 6 months. Has completed 8 weeks of physical therapy with minimal improvement. Failed trial of NSAIDs (ibuprofen 800mg TID). Clinical exam shows joint line tenderness, positive McMurray test, and limited range of motion. Suspect meniscal tear."

**Expected Result:** ✅ **APPROVED** (Auto-approved, meets all clinical criteria)

---

### **Scenario 2: High-Cost Surgery Requiring Review**
**Use Case:** Expensive procedure that needs clinical review

**Test Data:**
- Member ID: `1002`
- Provider ID: `PROV-124` (Dr. Sarah Johnson - Orthopedic Surgery)
- Procedure Code: `27447` (Total Knee Replacement)
- Diagnosis Code: `M17.11` (Unilateral primary osteoarthritis, right knee)
- Urgency: `STANDARD`
- Clinical Notes: "62-year-old with severe right knee OA. X-rays show Kellgren-Lawrence Grade 4 changes with bone-on-bone contact. Failed conservative management for 18 months including: PT, weight loss (lost 25 lbs), multiple intra-articular steroid injections, oral NSAIDs, and bracing. Pain significantly limiting ADLs - unable to climb stairs or walk >1 block."

**Expected Result:** ⏸️ **PENDING_REVIEW** (High-cost procedure >$20K requires clinical review per policy, even though clinical criteria are met)

---

### **Scenario 3: Emergency Cardiac Intervention**
**Use Case:** Urgent/emergency procedure that should auto-approve

**Test Data:**
- Member ID: `1003`
- Provider ID: `PROV-125` (Dr. Robert Lee - Cardiology)
- Procedure Code: `92928` (Coronary angioplasty with stent)
- Diagnosis Code: `I25.10` (Atherosclerotic heart disease)
- Urgency: `EMERGENCY`
- Clinical Notes: "68-year-old male presenting with NSTEMI. Troponins elevated at 4.2. EKG shows ST depression in V2-V4. Cardiac cath reveals 90% LAD stenosis. Patient unstable with ongoing chest pain despite maximal medical therapy. Requires urgent PCI."

**Expected Result:** ✅ **APPROVED** (Emergency cardiac intervention - auto-approved)

---

### **Scenario 4: Mental Health Services**
**Use Case:** Mental health therapy requiring PA

**Test Data:**
- Member ID: `1010`
- Provider ID: `PROV-132` (Dr. Emily White - Psychiatry)
- Procedure Code: `90837` (Psychotherapy 60 minutes)
- Diagnosis Code: `F32.1` (Major depressive disorder, moderate)
- Urgency: `URGENT`
- Clinical Notes: "28-year-old with moderate MDD. PHQ-9 score: 18. Failed 8-week trial of sertraline 100mg. Experiencing passive suicidal ideation (no plan or intent). Requesting intensive weekly psychotherapy in combination with medication adjustment. Patient reports significant functional impairment - missed 2 weeks of work, social isolation."

**Expected Result:** ✅ **APPROVED** (Mental health crisis with safety concerns)

---

### **Scenario 5: Complex Spinal Surgery**
**Use Case:** High-risk neurosurgery requiring peer review

**Test Data:**
- Member ID: `1027`
- Provider ID: `PROV-137` (Dr. Ryan Thomas - Neurosurgery)
- Procedure Code: `22630` (Lumbar spinal fusion)
- Diagnosis Code: `M43.16` (Spondylolisthesis, lumbar region)
- Urgency: `STANDARD`
- Clinical Notes: "45-year-old with Grade 2 L4-L5 spondylolisthesis. MRI shows significant foraminal stenosis with nerve root compression. Failed conservative treatment for 8 months: PT, epidural steroid injections (3), oral medications, activity modification. Persistent radicular symptoms with progressive neurologic deficit - new foot drop noted on exam. EMG confirms L5 radiculopathy."

**Expected Result:** ⏸️ **PENDING_REVIEW** (High-cost procedure >$20K requires peer review per policy, even though clinical criteria are met)

---

### **Scenario 6: Preventive Care Screening**
**Use Case:** Age-appropriate preventive screening

**Test Data:**
- Member ID: `1030`
- Provider ID: `PROV-141` (Dr. Brian Lewis - Ophthalmology)
- Procedure Code: `66984` (Cataract surgery with IOL)
- Diagnosis Code: `H25.11` (Age-related nuclear cataract, right eye)
- Urgency: `STANDARD`
- Clinical Notes: "72-year-old with progressive vision loss. Visual acuity: OD 20/70, OS 20/30. Patient reports significant difficulty with night driving and reading. Failed conservative management with stronger prescription glasses. Nuclear sclerosis 3+ on slit lamp exam. Cataract significantly affecting quality of life and ADLs."

**Expected Result:** ✅ **APPROVED** (Meets visual acuity criteria for cataract surgery)

---

### **Scenario 7: Diagnostic Procedure with Red Flags**
**Use Case:** Urgent diagnostic test due to concerning symptoms

**Test Data:**
- Member ID: `1008`
- Provider ID: `PROV-130` (Dr. Jennifer Park - Radiology)
- Procedure Code: `77065` (Diagnostic mammogram bilateral)
- Diagnosis Code: `N60.01` (Solitary cyst of right breast)
- Urgency: `URGENT`
- Clinical Notes: "45-year-old female with palpable 2cm left breast mass found on self-exam 1 week ago. No prior mammogram on file. Mass is firm, non-mobile, irregular borders. No family history of breast cancer. Urgent diagnostic mammogram needed to evaluate suspicious mass."

**Expected Result:** ✅ **APPROVED** (Alarm symptoms - palpable mass requires urgent evaluation)

---

### **Scenario 8: Cancer Treatment**
**Use Case:** Medically necessary oncology treatment

**Test Data:**
- Member ID: `1013`
- Provider ID: `PROV-134` (Dr. Amanda Taylor - Oncology)
- Procedure Code: `96413` (Chemotherapy administration IV)
- Diagnosis Code: `C50.911` (Malignant neoplasm of unspecified site of right female breast)
- Urgency: `STANDARD`
- Clinical Notes: "52-year-old with newly diagnosed Stage II invasive ductal carcinoma. ER+/PR+/HER2-. Post-lumpectomy, margins clear. Oncotype DX score: 26 (intermediate risk). Per NCCN guidelines, recommending adjuvant chemotherapy with AC-T regimen (4 cycles Adriamycin/Cytoxan followed by 4 cycles Taxol)."

**Expected Result:** ✅ **APPROVED** (Medically necessary cancer treatment per NCCN guidelines)

---

## 🔍 Quick Test Queries

### **Chat Interface Queries:**

1. **Eligibility Check:**
   - "Is member 1001 eligible for services on October 15, 2024?"
   - "Check eligibility for member 1010"

2. **Clinical Guidelines:**
   - "What are the clinical guidelines for MRI knee (CPT 73721)?"
   - "Show me approval criteria for total knee replacement"
   - "What procedures require prior authorization?"

3. **Analytics:**
   - "What's the overall PA approval rate?"
   - "Show me PA analytics for October 2024"
   - "What's the average PA decision time?"
   - "How many PAs were auto-approved?"

4. **Historical Cases:**
   - "Find similar PA cases for procedure code 73721"
   - "Show me past approvals for MRI procedures"
   - "What's the approval rate for cardiac procedures?"

5. **Member Lookups:**
   - "Find member 1001"
   - "Show me member 1003's prior authorizations"
   - "Look up member 1010"

6. **Provider Lookups:**
   - "Find provider PROV-123"
   - "Show me orthopedic surgeons"
   - "List all cardiologists"

---

## 📊 Expected Analytics Results

Based on the 50 PA records in the system:

- **Total PAs:** 50
- **Approved:** ~42 (84%)
- **Denied:** 0
- **Pending Review:** ~8 (16%)
- **Average Decision Time:** ~3.5 seconds
- **Auto-Approval Rate:** ~100% (all decided in <30 seconds)
- **Cost Savings:** $1,750 (50 PAs × $35 saved per PA)

---

## 🎬 Demo Flow Recommendations

### **Flow 1: Quick Win - Auto-Approval**
1. Submit Scenario 1 (MRI Knee)
2. Show all 4 steps completing
3. Highlight auto-approval and confidence score
4. Review tool results (eligibility ✓, guidelines ✓, similar cases ✓)

### **Flow 2: Complex Case - Clinical Review**
1. Submit Scenario 2 (Total Knee Replacement)
2. Show system identifying high-cost procedure
3. Demonstrate "Pending Review" decision
4. Explain peer review routing

### **Flow 3: Emergency - Immediate Approval**
1. Submit Scenario 3 (Cardiac Emergency)
2. Show urgent priority handling
3. Demonstrate rapid approval (<2 seconds)
4. Highlight emergency protocol

### **Flow 4: Analytics & Insights**
1. Navigate to Analytics tab
2. Show approval rates
3. Display decision time metrics
4. Highlight cost savings

### **Flow 5: Knowledge Assistant**
1. Navigate to Guidelines tab
2. Search for specific procedures
3. Show detailed clinical criteria
4. Demonstrate policy lookup

---

## 💡 Tips for Demo

1. **Start Simple:** Begin with Scenario 1 - clear case, meets all criteria
2. **Show Transparency:** Expand the "AI Tools Used" section to show tool results
3. **Highlight Speed:** Point out <30 second decision times
4. **Demonstrate Intelligence:** Show how system checks multiple factors
5. **Compare to Manual:** Mention typical 3-5 day manual PA process
6. **Show Edge Cases:** Use Scenarios 2, 5 to show clinical review routing
7. **Emergency Protocol:** Use Scenario 3 to show emergency handling

---

## ❓ Expected Questions & Answers

**Q: What happens if the member isn't eligible?**
A: The system will identify ineligibility in Step 1 and deny the PA with clear reason.

**Q: How does the system decide between approve/deny/review?**
A: Multi-factor analysis:
- Member eligibility (UC Functions)
- Clinical guidelines match (Knowledge Assistant)
- Historical approval patterns (Genie)
- Urgency level
- Cost thresholds
- Clinical documentation quality

**Q: Can we customize the decision logic?**
A: Yes! The rules are in the PA submission function and can be adjusted based on your organization's policies.

**Q: What if a tool is unavailable?**
A: Graceful degradation - the system will use available tools and may route to manual review if critical tools are down.

**Q: How do we handle appeals?**
A: Currently for demo purposes, but could integrate an appeals workflow with tracking and peer-to-peer review scheduling.

---

**Ready for Demo!** 🚀

