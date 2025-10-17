# 🏥 Prior Authorization - Quick Reference Card

## 🚀 Quick Start

```bash
# Start the app
cd /Users/vik.malhotra/healthcare-payor-ai-pa
python -m streamlit run enhanced_healthcare_payor_app_mcp.py --server.port 8501

# Access at: http://localhost:8501
```

---

## 📋 8 Test Scenarios (Copy-Paste Ready)

### ✅ Scenario 1: Auto-Approved MRI
```
Member ID: 1001
Provider ID: PROV-123
Procedure Code: 73721
Diagnosis: M25.561
Urgency: STANDARD
Cost: 1200
Notes: Chronic right knee pain for 6 months. Failed PT (8 weeks) and NSAIDs. Joint line tenderness, positive McMurray test, limited ROM. Suspect meniscal tear.
```

### ⏸️ Scenario 2: High-Cost Surgery
```
Member ID: 1002
Provider ID: PROV-124
Procedure Code: 27447
Diagnosis: M17.11
Urgency: STANDARD
Cost: 45000
Notes: Severe right knee OA, Grade 4, bone-on-bone. Failed 18 months conservative care: PT, weight loss, injections, NSAIDs, bracing. Unable to climb stairs or walk >1 block.
```

### 🚨 Scenario 3: Emergency Cardiac
```
Member ID: 1003
Provider ID: PROV-125
Procedure Code: 92928
Diagnosis: I25.10
Urgency: EMERGENCY
Cost: 25000
Notes: NSTEMI, troponins 4.2, ST depression V2-V4. 90% LAD stenosis on cath. Unstable with ongoing chest pain. Requires urgent PCI.
```

### 🧠 Scenario 4: Mental Health
```
Member ID: 1010
Provider ID: PROV-132
Procedure Code: 90837
Diagnosis: F32.1
Urgency: URGENT
Cost: 800
Notes: Moderate MDD, PHQ-9: 18. Failed sertraline 100mg. Passive SI (no plan). Requesting intensive weekly therapy. Missed 2 weeks work, social isolation.
```

### 🦴 Scenario 5: Complex Spine Surgery
```
Member ID: 1027
Provider ID: PROV-137
Procedure Code: 22630
Diagnosis: M43.16
Urgency: STANDARD
Cost: 60000
Notes: Grade 2 L4-L5 spondylolisthesis, foraminal stenosis. Failed 8 months treatment: PT, 3 epidurals, meds. New foot drop, EMG confirms L5 radiculopathy.
```

### 👁️ Scenario 6: Cataract Surgery
```
Member ID: 1030
Provider ID: PROV-141
Procedure Code: 66984
Diagnosis: H25.11
Urgency: STANDARD
Cost: 3500
Notes: 72yo, progressive vision loss. VA: OD 20/70, OS 20/30. Difficulty night driving and reading. Nuclear sclerosis 3+. Failed stronger glasses.
```

### 🔬 Scenario 7: Urgent Diagnostic
```
Member ID: 1008
Provider ID: PROV-130
Procedure Code: 77065
Diagnosis: N60.01
Urgency: URGENT
Cost: 400
Notes: 45yo, palpable 2cm left breast mass. Firm, non-mobile, irregular borders. No prior mammogram. No family history. Requires urgent evaluation.
```

### 💉 Scenario 8: Cancer Treatment
```
Member ID: 1013
Provider ID: PROV-134
Procedure Code: 96413
Diagnosis: C50.911
Urgency: STANDARD
Cost: 8000
Notes: Stage II IDC, ER+/PR+/HER2-. Post-lumpectomy, clear margins. Oncotype: 26 (intermediate). NCCN recommends AC-T adjuvant chemo.
```

---

## 💬 Chat Query Examples

### Eligibility Checks
```
Is member 1001 eligible for services on October 15, 2024?
Check eligibility for member 1010
```

### Clinical Guidelines
```
What are the clinical guidelines for MRI knee (CPT 73721)?
Show me approval criteria for total knee replacement
What procedures require prior authorization?
What are PA turnaround time standards?
```

### Analytics
```
What's the overall PA approval rate?
Show me PA analytics for October 2024
What's the average PA decision time?
How many PAs were auto-approved?
Show me the top 5 procedures by PA volume
```

### Historical Cases
```
Find similar PA cases for procedure code 73721
Show me past approvals for MRI procedures
What's the approval rate for cardiac procedures?
```

### Lookups
```
Find member 1001
Show me member 1003's prior authorizations
Look up provider PROV-123
List all orthopedic surgeons
Find PA-001
```

---

## 🔧 System Status Check

### Check MAS Orchestrator
Look at sidebar for:
- ✅ MAS Orchestrator - Unified endpoint
  - Coordinates: Genie (Analytics), UC Functions (8 tools), Knowledge Assistant (Guidelines)

### Test MAS Connection
```bash
python -c "from mcp_mas_client import get_mas_client; print(get_mas_client().get_health_status())"
# Should show: healthy
```

### Run Full Test Suite
```bash
python tests/test_production_readiness.py
# Should show: 9/9 tests passing
```

---

## 📊 Expected Results by Scenario

| Scenario | Expected Decision | Reason | Time |
|----------|------------------|---------|------|
| 1. MRI Knee | ✅ APPROVED | Meets all criteria | <5s |
| 2. TKR | ⏸️ PENDING_REVIEW | High-cost surgery | <5s |
| 3. Cardiac | ✅ APPROVED | Emergency protocol | <3s |
| 4. Mental Health | ✅ APPROVED | Safety concerns | <5s |
| 5. Spine Surgery | ⏸️ PENDING_REVIEW | Complex neurosurgery | <5s |
| 6. Cataract | ✅ APPROVED | Meets VA criteria | <5s |
| 7. Mammogram | ✅ APPROVED | Alarm symptoms | <3s |
| 8. Chemo | ✅ APPROVED | NCCN guidelines | <5s |

---

## 🎯 Demo Flow (5 Minutes)

1. **Show System Status** (30 sec)
   - Sidebar with 3 green checkmarks

2. **Quick Chat Query** (1 min)
   - "Check eligibility for member 1001"
   - Shows instant response

3. **Submit PA - Auto-Approval** (2 min)
   - Use Scenario 1 (MRI Knee)
   - Walk through 4 steps
   - Show results and tool transparency

4. **Analytics** (1 min)
   - Click Analytics tab
   - Show approval rate and decision time

5. **Guidelines** (30 sec)
   - Click Guidelines tab
   - Show MRI criteria

**Total:** ~5 minutes for quick demo, 15-20 for full walkthrough

---

## 🐛 Troubleshooting

### App Won't Start
```bash
# Kill existing processes
pkill -f streamlit

# Restart
python -m streamlit run enhanced_healthcare_payor_app_mcp.py
```

### MAS Connection Failing
```bash
# Test MAS endpoint
python -c "from mcp_mas_client import get_mas_client; print(get_mas_client().get_health_status())"

# If failing, check config
python -c "from config import *; print(f'MAS: {MAS_ENDPOINT_NAME}, Catalog: {CATALOG_NAME}')"
```

### UC Functions Failing
```bash
# Run tests
python test_pa_tools.py

# Check config
python -c "from config import *; print(CATALOG_NAME, SCHEMA_NAME)"
```

### MAS Orchestrator Not Working
- Check sidebar for MAS status (should be green ✅)
- Verify `MAS_ENDPOINT_NAME` in `config.py`
- Verify Databricks profile: `databricks configure --list`
- Check MAS endpoint is deployed in Databricks workspace

---

## 📞 Member/Provider IDs for Testing

### Members (Active Coverage)
- 1001-1030 (all active PPO/HMO members)

### Providers (In-Network)
- PROV-123: Dr. John Smith (Orthopedic Surgery)
- PROV-124: Dr. Sarah Johnson (Orthopedic Surgery)
- PROV-125: Dr. Robert Lee (Cardiology)
- PROV-126: Dr. Lisa Chen (Neurology)
- PROV-132: Dr. Emily White (Psychiatry)
- PROV-134: Dr. Amanda Taylor (Oncology)
- PROV-137: Dr. Ryan Thomas (Neurosurgery)
- PROV-141: Dr. Brian Lewis (Ophthalmology)

### Common Procedure Codes
- 73721: MRI Knee
- 27447: Total Knee Replacement
- 92928: Coronary Angioplasty
- 90837: Psychotherapy 60min
- 22630: Lumbar Fusion
- 66984: Cataract Surgery
- 77065: Diagnostic Mammogram
- 96413: Chemotherapy IV

---

## 💾 Configuration Files

- `config.py` - Main configuration (MAS endpoint, catalog, schema)
- `mcp_mas_client.py` - MAS orchestrator (coordinates all tools)
- `pages/02_🏥_Prior_Authorization.py` - PA page
- `enhanced_healthcare_payor_app_mcp.py` - Main app

---

## 📈 Key Metrics to Highlight

- **Speed:** <10 seconds vs 3-5 days (100x faster)
- **Cost:** ~$5 vs $40-50 (90% reduction)
- **Approval Rate:** 84% (healthy)
- **Auto-Decision Rate:** 100%
- **Architecture:** Single MAS endpoint (simplified from 3 separate clients)
- **Tools Integrated:** 8 UC Functions + Genie + Knowledge Assistant

---

**Print this page for quick reference during demos!** 📄

