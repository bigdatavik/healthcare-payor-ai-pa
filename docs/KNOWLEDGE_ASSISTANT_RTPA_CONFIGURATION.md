# 🤖 Knowledge Assistant Configuration for RTPA

**Purpose:** Complete configuration guide for setting up Knowledge Assistant with RTPA clinical guidelines and policies.

**Data Location:** `/Volumes/my_catalog/payor_pa/rtpa_knowledge/`

---

## 📋 **Quick Configuration Reference**

### **Knowledge Assistant Settings**

| Field | Value |
|-------|-------|
| **Name** | `Prior Authorization Guidelines` |
| **Endpoint Name** | `rtpa-knowledge-assistant` (or your existing endpoint) |
| **Description** | See "Short Description" below |
| **Content Description** | See "Detailed Description" below |
| **Data Source Type** | Unity Catalog Volume |
| **Volume Path** | `/Volumes/my_catalog/payor_pa/rtpa_knowledge/` |
| **Files** | `pa_clinical_guidelines.txt`, `pa_policies_procedures.txt` |
| **Sync Schedule** | Daily (or as needed) |

---

## 📝 **Description (Short Summary)**

**Option 1 - Concise:**
```
Prior Authorization clinical guidelines, policies, and procedures for real-time PA decision support. Includes evidence-based criteria for 10+ procedure types and general PA policies.
```

**Option 2 - Detailed:**
```
Healthcare payor prior authorization (PA) knowledge base containing clinical guidelines for common procedures (MRI, cardiac, orthopedic, etc.), PA policies and procedures, turnaround time requirements, medical necessity criteria, and appeal processes. Used by AI agents for real-time PA decision support.
```

**Recommendation:** Use Option 2 for better context

---

## 📄 **Content Description (Detailed)**

Copy this into the "Describe the Content" field:

```
This knowledge base contains two main document types:

**Clinical Guidelines (pa_clinical_guidelines.txt):**
- Evidence-based approval criteria for 10+ medical procedures
- Procedure categories: Diagnostic Imaging (MRI, CT), Orthopedic Surgery, Cardiac Procedures, Gastroenterology, Wound Care, Mental Health, Specialty Pharmacy, Sleep Medicine, Obstetric Imaging
- Each guideline includes: procedure description, clinical indications, required documentation, exclusion criteria, and special considerations
- Examples: MRI Knee guidelines require 3+ months of documented pain and failed conservative treatment

**PA Policies & Procedures (pa_policies_procedures.txt):**
- Services requiring prior authorization
- Services NOT requiring prior authorization (emergency care, preventive services)
- Turnaround time standards: Standard (72 hours), Urgent (24 hours), Emergency (1 hour)
- Decision categories: Approve, Deny, Pend for More Information
- Appeal process and timelines
- Medical necessity definition and criteria
- Retroactive review policies
- Experimental/investigational procedure criteria

**Use Cases:**
- Answer questions about PA requirements for specific procedures
- Provide clinical criteria for approval decisions
- Explain PA policies and turnaround times
- Support AI-powered PA decision making
- Help providers understand PA requirements

**Key Topics:**
- Clinical guidelines by procedure code
- Medical necessity criteria
- Prior authorization policies
- Appeal procedures
- Turnaround time requirements
- Documentation requirements
```

---

## 🗂️ **Document Details**

### **File 1: pa_clinical_guidelines.txt**

**Size:** ~8KB  
**Format:** Plain text  
**Structure:** Organized by procedure category

**Contents:**
1. **Diagnostic Imaging**
   - MRI Knee (CPT 73721)
   - CT Chest (CPT 71250)

2. **Orthopedic Surgery**
   - Total Knee Replacement (CPT 27447)
   - Spinal Fusion (CPT 22612)

3. **Cardiac Procedures**
   - Cardiac Catheterization (CPT 93458)
   - Stress Test (CPT 93015)

4. **Gastroenterology**
   - Colonoscopy (CPT 45378)
   - Upper Endoscopy (CPT 43235)

5. **Wound Care**
   - Hyperbaric Oxygen Therapy (CPT 99183)

6. **Mental Health**
   - Inpatient Psychiatric Care (Revenue Code 124)

7. **Specialty Pharmacy**
   - Biologic Medications (HCPCS J-codes)

8. **Sleep Medicine**
   - Sleep Study (CPT 95810)

9. **Obstetric Imaging**
   - Fetal Ultrasound (CPT 76805)

10. **Emergency Protocols**
    - Life-threatening conditions
    - Retroactive PA review

---

### **File 2: pa_policies_procedures.txt**

**Size:** ~3KB  
**Format:** Plain text  
**Structure:** Policy sections

**Contents:**
1. **Services Requiring PA**
   - Elective surgeries
   - Advanced imaging
   - Specialty medications
   - Durable medical equipment

2. **Services NOT Requiring PA**
   - Emergency care
   - Preventive services
   - Primary care visits
   - Generic medications

3. **Turnaround Time Standards**
   - Standard: 72 hours
   - Urgent: 24 hours
   - Emergency: 1 hour

4. **Decision Categories**
   - Approve
   - Deny
   - Pend for More Information

5. **Appeal Process**
   - Peer-to-peer review
   - External review
   - Timelines

6. **Medical Necessity Definition**
   - Evidence-based criteria
   - Clinical appropriateness

7. **Retroactive Review**
   - Emergency situations
   - Documentation requirements

8. **Experimental/Investigational**
   - Criteria for exclusion
   - Clinical trial participation

---

## 🎯 **Example Questions Knowledge Assistant Should Answer**

### **Clinical Guidelines Questions:**

1. **"What are the clinical guidelines for MRI knee procedures?"**
   - **Expected Answer:** Returns MRI knee criteria including 3+ months documented pain, failed conservative treatment, clinical exam findings, and exclusion criteria

2. **"What documentation is required for cardiac catheterization PA?"**
   - **Expected Answer:** Lists required documentation including cardiac history, prior testing, symptoms, risk factors

3. **"What are the criteria for approving spinal fusion surgery?"**
   - **Expected Answer:** Returns spinal fusion guidelines with indications, failed treatments, imaging requirements

4. **"When is hyperbaric oxygen therapy approved?"**
   - **Expected Answer:** Lists approved indications for HBOT including wound types and documentation needs

---

### **Policy & Procedure Questions:**

5. **"What's the turnaround time for urgent PAs?"**
   - **Expected Answer:** 24 hours for urgent requests

6. **"What services don't require prior authorization?"**
   - **Expected Answer:** Lists emergency care, preventive services, primary care visits, generic medications

7. **"What's the appeal process for denied PAs?"**
   - **Expected Answer:** Describes peer-to-peer review, external review options, and timelines

8. **"How is medical necessity defined?"**
   - **Expected Answer:** Explains evidence-based criteria and clinical appropriateness standards

---

### **Decision Support Questions:**

9. **"Should I approve a PA for MRI knee for a 45-year-old with 2 months of pain?"**
   - **Expected Answer:** No, guidelines require 3+ months of documented pain and failed conservative treatment

10. **"Can I auto-approve a colonoscopy for a 55-year-old with no symptoms?"**
    - **Expected Answer:** Yes, if for routine screening (age-appropriate preventive care)

---

## 🔧 **Setup Steps**

### **Step 1: Verify Data Files Exist**

```python
# In Databricks notebook
dbutils.fs.ls("/Volumes/my_catalog/payor_pa/rtpa_knowledge/")

# Expected output:
# - pa_clinical_guidelines.txt (~8KB)
# - pa_policies_procedures.txt (~3KB)
```

---

### **Step 2: Create Knowledge Assistant Endpoint**

**Option A: Use Existing Endpoint**
- If you already have a Knowledge Assistant endpoint, add this Volume as a new data source

**Option B: Create New Endpoint**
1. Go to **AI & ML** → **Serving** → **Create Serving Endpoint**
2. Select **Knowledge Assistant**
3. Name: `rtpa-knowledge-assistant`
4. Add data source: Volume path above

---

### **Step 3: Configure Endpoint**

1. **Name:** `rtpa-knowledge-assistant` (or use existing)
2. **Description:** Use "Short Description" from above
3. **Data Source:**
   - Type: Unity Catalog Volume
   - Path: `/Volumes/my_catalog/payor_pa/rtpa_knowledge/`
4. **Content Description:** Use "Detailed Description" from above
5. **Sync Schedule:** Daily (or as needed)
6. **Save & Deploy**

---

### **Step 4: Wait for Indexing**

- Initial indexing takes 2-5 minutes
- Status will change from "Pending" → "Ready"
- Monitor in Serving Endpoints UI

---

### **Step 5: Test the Endpoint**

**Test Query 1:**
```
Question: "What are the clinical guidelines for MRI knee?"
Expected: Returns MRI knee criteria with 3+ months pain requirement
```

**Test Query 2:**
```
Question: "What's the turnaround time for urgent PAs?"
Expected: Returns 24 hours
```

**Test Query 3:**
```
Question: "What services don't require PA?"
Expected: Lists emergency care, preventive services, etc.
```

---

### **Step 6: Update config.py**

```python
# In config.py
KNOWLEDGE_ASSISTANT_ENDPOINT_ID = "rtpa-knowledge-assistant"  # Update if new endpoint
```

---

## 🔗 **Integration with RTPA System**

### **How It's Used:**

1. **In Chat Interface:**
   - User asks: "What are the PA requirements for MRI?"
   - Agent routes to Knowledge Assistant
   - Returns clinical guidelines

2. **In PA Submission Form:**
   - User selects procedure code
   - System queries Knowledge Assistant for guidelines
   - Displays relevant criteria

3. **In Decision Logic:**
   - AI agent checks clinical guidelines
   - Validates against requirements
   - Makes approval/denial decision

---

## 📊 **Expected Performance**

| Metric | Target | Notes |
|--------|--------|-------|
| Query Response Time | <2 seconds | For simple questions |
| Accuracy | 95%+ | With proper citations |
| Relevance | 90%+ | Returns correct guideline |
| Citation Quality | High | Points to specific sections |

---

## 🧪 **Test Queries by Category**

### **Category 1: Specific Procedure Guidelines**
```
1. "What are the guidelines for MRI knee?"
2. "Show me cardiac catheterization criteria"
3. "What's required for spinal fusion approval?"
4. "When is colonoscopy approved?"
5. "What are the criteria for sleep studies?"
```

### **Category 2: General PA Policies**
```
6. "What's the standard PA turnaround time?"
7. "Which services need prior authorization?"
8. "What services don't need PA?"
9. "How do I appeal a denied PA?"
10. "What is medical necessity?"
```

### **Category 3: Documentation Requirements**
```
11. "What documentation is needed for cardiac procedures?"
12. "What clinical notes are required for MRI?"
13. "What tests must be done before spinal surgery?"
14. "What's needed for specialty pharmacy PA?"
```

### **Category 4: Decision Support**
```
15. "Should I approve MRI for 2 months of pain?"
16. "Can I auto-approve preventive colonoscopy?"
17. "Is emergency care subject to PA?"
18. "What's the criteria for experimental procedures?"
```

---

## 🔍 **Troubleshooting**

### **Issue: Knowledge Assistant returns "No relevant information found"**

**Solutions:**
1. Verify files exist in Volume path
2. Check indexing status (should be "Ready")
3. Try more specific questions
4. Re-sync the endpoint

---

### **Issue: Answers are not accurate**

**Solutions:**
1. Check content description - ensure it's detailed
2. Verify file contents are correct
3. Try rephrasing the question
4. Add more context to the query

---

### **Issue: Slow response times**

**Solutions:**
1. Check endpoint status (should be "Ready")
2. Verify Volume is accessible
3. Consider increasing endpoint resources
4. Check for concurrent query load

---

## 📚 **Additional Configuration Options**

### **Advanced Settings:**

**Chunk Size:**
- Default: 512 tokens
- Recommendation: 512-1024 for clinical guidelines

**Overlap:**
- Default: 50 tokens
- Recommendation: 50-100 to maintain context

**Top K Results:**
- Default: 5
- Recommendation: 3-5 for focused answers

**Similarity Threshold:**
- Default: 0.7
- Recommendation: 0.6-0.8 for balance

---

## 🎯 **Success Criteria**

### **Knowledge Assistant is properly configured when:**

✅ All test queries return relevant answers  
✅ Citations point to correct documents  
✅ Response time < 2 seconds  
✅ Accuracy > 95%  
✅ Integration with RTPA app works  
✅ Clinical guidelines are correctly retrieved  
✅ Policy questions are answered accurately

---

## 📝 **Maintenance**

### **Regular Tasks:**

**Weekly:**
- Review query logs
- Check for common unanswered questions
- Update guidelines if needed

**Monthly:**
- Analyze performance metrics
- Update content descriptions if needed
- Re-index if content changed

**Quarterly:**
- Review and update clinical guidelines
- Update policies based on regulatory changes
- Optimize endpoint configuration

---

## 🔗 **Related Documentation**

- `docs/RTPA_IMPLEMENTATION_GUIDE.md` - Full RTPA implementation
- `docs/RTPA_EXECUTION_GUIDE.md` - Step-by-step execution
- `data/pa_clinical_guidelines.txt` - Source content
- `data/pa_policies_procedures.txt` - Source content
- `notebooks/define_rtpa_uc_tables_and_functions.ipynb` - Creates Volume and files

---

## 📞 **Support**

**Questions?**
- Check Databricks Knowledge Assistant documentation
- Review test queries above
- Verify configuration settings
- Check endpoint logs

---

**Last Updated:** October 5, 2025  
**Endpoint:** `rtpa-knowledge-assistant` (or your existing endpoint)  
**Volume Path:** `/Volumes/my_catalog/payor_pa/rtpa_knowledge/`  
**Files:** 2 (pa_clinical_guidelines.txt, pa_policies_procedures.txt)

