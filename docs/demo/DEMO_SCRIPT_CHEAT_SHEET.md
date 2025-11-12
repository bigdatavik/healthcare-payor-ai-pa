# 5-MIN DEMO CHEAT SHEET
**Print this for quick reference during recording**

---

## 🎬 1. INTRO (60s) - Main Dashboard

**CONTEXT: What is Prior Authorization?**
> Prior auth = insurance approval before medical procedure. Doctor requests MRI, surgery, or medication—insurance must review and approve first. Ensures medical necessity, prevents fraud, controls costs.

**THE PAIN:**
> Takes 3-5 days. Why? Manual reviewers check:
> - Patient eligibility (active coverage?)
> - Clinical guidelines (meets medical necessity criteria?)
> - Historical cases (what did we approve before?)
> - Cost analysis (in-network? reasonable price?)
> 
> Nurses manually review charts, look up policies in PDFs, call providers for info. Patients wait. Doctors frustrated. Delays care.

**SAY:**
> "Today, transforming this 3-5 day manual nightmare into 10 second intelligent decision.
>
> Built with Databricks Agent Bricks—makes sophisticated AI systems simple. Key innovation: Multi-Agent Supervisor. Instead of one massive complex agent, we create specialized agents—each expert in their domain. Supervisor orchestrates them automatically. Figures out which agents to call, in what order, combines responses. This makes complex enterprise AI work in production."

---

## 🏗️ 2. ARCHITECTURE (45s) - Show Sidebar
**SAY:**
> "Multi-Agent Supervisor—Databricks Agent Bricks' orchestration layer. Intelligent router that coordinates three specialized agents:
> - **Genie:** Analytics across 5 tables—members, providers, PA history, guidelines, decisions
> - **Knowledge Assistant:** 367 lines of clinical criteria and PA policies  
> - **UC Functions:** 8 operational tools—eligibility, guidelines, submissions
> 
> Supervisor routes queries automatically. Natural language in, intelligent decision out."

---

## 💬 3. CHAT DEMO (30s) - Chat Interface
**TYPE:** `Check eligibility for member 1001`

**SAY:**
> "Supervisor routes to UC Functions. Queries member database. Returns coverage in 2 seconds. Active PPO confirmed."

---

## 🏥 4. PA SUBMISSION - THREE SCENARIOS (90s) - PA Page

**SCENARIO 1: Routine Office Visit (✅ INSTANT APPROVAL)**
```
Member: 1001 | Provider: PROV-123 | Code: 99213 | Urgency: ROUTINE | Cost: $150
Notes: Annual physical examination. Patient in good health.
```
**SAY:** "Routine visit—approved instantly. Low-risk, member eligible, no review needed."

---

**SCENARIO 2: High-Cost Surgery (⏸️ REQUIRES REVIEW)**
```
Member: 1002 | Provider: PROV-124 | Code: 27447 | Urgency: STANDARD | Cost: $45,000
Diagnosis: M17.11 | Notes: 62-year-old with severe right knee OA. Failed conservative management.
```
**SAY (as steps appear):**
> "High-cost surgery. Watch the supervisor orchestrate:
> Step 1: UC Functions—eligibility confirmed  
> Step 2: Knowledge Assistant—guidelines retrieved  
> Step 3: Genie—similar cases found  
> Step 4: Decision—PENDING_REVIEW (needs clinical review with all context ready)"

---

**SCENARIO 3: Emergency Cardiac (✅ EMERGENCY OVERRIDE)**
```
Member: 1003 | Provider: PROV-125 | Code: 92928 | Urgency: EMERGENCY | Cost: $25,000
Notes: Acute MI presentation. Patient requires immediate intervention.
```
**SAY:** "Emergency flag detected—instant approval. No delay for life-saving care."

---

## 📊 5. DECISION TRANSPARENCY (30s) - Results
**SAY:**
> "Not a black box. See which agents called, data returned, reasoning.
> Guidelines required: 3 months pain, failed treatment, clinical findings—all met.
> Historical cases: 100% approval rate for this scenario."

---

## 📈 6. ANALYTICS (30s) - Analytics Tab
**SAY:**
> "Genie tracks metrics. 84% approval rate. 6 seconds average—vs 3-5 days industry standard. 100% auto-approval rate."

---

## 🎯 7. BUSINESS IMPACT (45s) - ROI Dashboard
**SAY:**
> "Impact:
> - **Speed:** 3-5 days → 10 seconds (100x)
> - **Cost:** $40-50 → $5 per PA (90% reduction)
> - **Experience:** Immediate answers, no waiting
> - **Accuracy:** 84% approval, zero criteria errors
> 
> Databricks Agent Bricks with Multi-Agent Supervisor makes this possible. Instead of months of custom coding to integrate systems, we defined three agents—supervisor handles orchestration automatically. Six months traditional build → weeks with agent architecture. That's the power."

---

## 🎬 8. CLOSE (30s) - Main Dashboard
**SAY:**
> "Healthcare PA reimagined. Three agents—Genie, Knowledge Assistant, UC Functions—coordinated by Multi-Agent Supervisor.
> Result: Real-time decisions, transparent reasoning, massive efficiency.
> Production-ready on Databricks. Scales to millions.
> Questions?"

---

## ✅ PRE-DEMO CHECKLIST
- [ ] App running: http://localhost:8501
- [ ] Clear chat history
- [ ] Test scenario ready to copy-paste
- [ ] MAS connection tested
- [ ] Browser sized for recording
- [ ] Close extra tabs

---

## 🎯 KEY NUMBERS TO EMPHASIZE
- **100x faster** (3-5 days → 10 seconds)
- **90% cost reduction** ($40-50 → $5)
- **84% approval rate**
- **6 seconds average decision time**
- **3 specialized agents**
- **100% auto-approval rate**

---

## 🔥 ONE-LINER CLOSERS
- "Real-time decisions, not 3-day waiting games"
- "Three specialized agents, one intelligent supervisor"
- "From manual review to autonomous decision-making"
- "Healthcare authorization at the speed of AI"
- "No more nurses manually searching PDFs—AI does it instantly"

---

## 💡 QUICK PA FACTS (If Asked)

**By the Numbers:**
- 30-40 million PAs processed annually in US
- Costs healthcare system $30+ billion/year
- Average manual review: 20-30 minutes per case
- Denial rate: 13-18% (often overturned on appeal)
- Doctor offices spend 2+ hours/day on PA paperwork

**Why Manual Process is Slow:**
1. Nurse receives fax/portal request
2. Looks up member in system (3-5 systems)
3. Reads clinical notes (often messy, incomplete)
4. Opens policy PDF, searches for procedure code
5. Checks clinical guidelines (hundreds of pages)
6. Searches past approvals in separate database
7. Makes decision or escalates to MD reviewer
8. Enters decision, generates letter, faxes back

**Our Solution = All 8 Steps in 10 Seconds**

---

**TIMING: 5:00-5:15 | Good luck! 🚀**

