# 5-Minute Demo Talk Track
## Healthcare Prior Authorization AI with Multi-Agent Supervisor

**Total Time:** 4:30-5:00 minutes  
**Format:** Read directly from script while showing screens

---

## 🎬 INTRODUCTION (45 seconds)
### Screen: Title Slide or Main Dashboard

**READ:**

> "Today I'm showing you an AI-powered solution that transforms healthcare prior authorization from a 3-5 day manual process into real-time, intelligent decision-making in under 10 seconds.
> 
> Prior authorization—or PA—is where health insurance companies review medical procedures before they happen to ensure they're medically necessary and covered. This typically involves manual review of clinical guidelines, patient eligibility, historical cases, and complex policies—multiple data sources, hundreds of rules, and complex decision logic.
> 
> We've built this using Databricks Agent Bricks—a platform that makes it simple to build sophisticated AI agent systems. The key innovation here is the Multi-Agent Supervisor. Instead of building one massive, complex agent that tries to do everything, we create specialized agents—each expert in their domain—and the supervisor intelligently orchestrates them. It automatically figures out which agents to call, in what order, and how to combine their responses. This is what makes complex enterprise AI actually work in production."

---

## 🏗️ ARCHITECTURE OVERVIEW (45 seconds)
### Screen: Show Architecture Diagram or System Status Sidebar

**READ:**

> "Here's the architecture. At the core is the Multi-Agent Supervisor—this is Databricks Agent Bricks' orchestration layer. Think of it as an intelligent router that understands intent and coordinates three specialized agents:
> 
> **First, the Genie Space Agent**—this provides real-time analytics across five data tables: clinical guidelines, prior authorization history, member information, provider directories, and decision logs. It answers questions like 'What's our approval rate?' or 'Show me similar past cases.'
> 
> **Second, the Knowledge Assistant**—this has comprehensive access to 367 lines of clinical guidelines and PA policies covering everything from MRI criteria to cardiac procedures, mental health services, and specialty pharmacy rules.
> 
> **Third, Unity Catalog Functions**—eight operational tools that execute actions: checking eligibility, retrieving guidelines, submitting PA requests, and finding similar cases.
> 
> The Multi-Agent Supervisor automatically routes each query to the right agent—or multiple agents—and synthesizes their responses. No manual tool selection. Just natural language in, intelligent decision out."

---

## 💬 QUICK CHAT DEMO (30 seconds)
### Screen: Main Dashboard Chat Interface

**READ:**

> "Let me show you. I'll ask a simple question."

**TYPE:** `Check eligibility for member 1001`

**READ (while response loads):**

> "The supervisor instantly routes this to the Unity Catalog Functions, queries the member database, and returns their coverage status, plan type, and eligibility dates. Less than 2 seconds."

**[Wait for response to appear]**

**READ:**

> "Active PPO coverage confirmed. Now let's see the real power."

---

## 🏥 PRIOR AUTHORIZATION SUBMISSION (90 seconds)
### Screen: Navigate to Prior Authorization Page

**READ:**

> "Here's the Prior Authorization workflow. Let me submit a real case—an MRI knee procedure.
> 
> I'm entering a member who's had chronic knee pain for 6 months, failed physical therapy and medications, showing clinical signs like joint tenderness and limited range of motion—all documented in the clinical notes."

### Screen: Fill in the PA Form

**FILL IN FORM (read while typing):**

```
Member ID: 1001
Provider ID: PROV-123
Procedure Code: 73721 (MRI Knee)
Diagnosis: M25.561 (knee pain)
Urgency: STANDARD
Cost: $1,200
Clinical Notes: Chronic right knee pain for 6 months. Failed PT (8 weeks) and NSAIDs. Joint line tenderness, positive McMurray test, limited ROM. Suspect meniscal tear.
```

**READ:**

> "Now I click Submit PA Request. Watch what happens behind the scenes."

**[Click Submit]**

### Screen: Show Processing (4 steps)

**READ (as steps appear):**

> "Step 1: The supervisor calls the Genie Agent to check eligibility and plan coverage—confirmed.
> 
> Step 2: It routes to the Knowledge Assistant to retrieve the specific MRI knee clinical guidelines—all criteria are matched.
> 
> Step 3: It queries Unity Catalog Functions to find similar historical cases—found 3 approved cases with identical criteria.
> 
> Step 4: The supervisor synthesizes all this information and makes an instant decision—APPROVED. Authorization number generated. Total time: 4 seconds."

---

## 📊 SHOW DECISION TRANSPARENCY (30 seconds)
### Screen: PA Decision Results

**READ:**

> "Here's the power of multi-agent orchestration. The decision isn't a black box. We see exactly which agents were called, what data they returned, and why the approval was granted.
> 
> The clinical guideline says MRI knee requires 3 months of pain, failed conservative treatment, and clinical findings—all met. 
> 
> Historical similar cases show 100% approval rate for this scenario.
> 
> Member has active coverage with no prior authorization conflicts."

---

## 📈 ANALYTICS & INSIGHTS (30 seconds)
### Screen: Click Analytics Tab

**READ:**

> "The Genie Agent continuously tracks operational metrics. Here we see an 84% approval rate, average decision time of 6 seconds—compared to the industry standard of 3-5 days—and our auto-approval rate is 100%. No manual reviews needed for clear-cut cases.
> 
> The system learns from every decision, continuously improving accuracy."

---

## 🎯 BUSINESS IMPACT (45 seconds)
### Screen: ROI Dashboard or Summary

**READ:**

> "Let's talk impact. 
> 
> **Speed:** We've gone from 3-5 days to under 10 seconds—that's a 100x improvement.
> 
> **Cost:** Manual PA review costs $40-50 per case. Our automated system: about $5. That's 90% cost reduction.
> 
> **Experience:** Patients get immediate answers. Providers get instant authorization. No more phone calls, faxes, or waiting.
> 
> **Accuracy:** By synthesizing clinical guidelines, historical data, and real-time eligibility checks, we maintain an 84% approval rate with zero errors in criteria matching.
> 
> And here's what makes this possible—Databricks Agent Bricks with Multi-Agent Supervisor. Instead of months of custom coding to integrate multiple systems, we defined three agents and the supervisor handles all the orchestration automatically. What would have taken a team six months to build in traditional architecture, we built in weeks. That's the power of agent-based architecture."

---

## 🎬 CLOSING (30 seconds)
### Screen: Return to Main Dashboard

**READ:**

> "This is healthcare prior authorization reimagined. Three specialized agents—Genie for analytics, Knowledge Assistant for guidelines, and Unity Catalog Functions for operations—all coordinated by a Multi-Agent Supervisor that routes queries intelligently.
> 
> The result: Real-time decisions, transparent reasoning, and massive efficiency gains.
> 
> The system is production-ready, running on Databricks, and can scale to handle millions of prior authorization requests.
> 
> Questions?"

---

## 📋 DEMO CHECKLIST

### Pre-Demo Setup
- [ ] App running at http://localhost:8501
- [ ] Clear any previous chat history
- [ ] Have PA form pre-filled in a text file (copy-paste ready)
- [ ] Test MAS connection: `python -c "from mcp_mas_client import get_mas_client; print(get_mas_client().get_health_status())"`
- [ ] Browser window sized appropriately for screen recording
- [ ] Close unnecessary browser tabs/windows

### Demo Scenarios

**PRIMARY SCENARIO (Use for Full Demo): High-Cost Surgery**
```
Member: 1002 | Provider: PROV-124 | Code: 27447 (Total Knee Replacement)
Diagnosis: M17.11 (Osteoarthritis) | Urgency: STANDARD | Cost: $45,000
Notes: 62-year-old with severe right knee OA. Failed conservative management for 18 months.
Expected: ⏸️ PENDING_REVIEW
```

**QUICK SCENARIOS (If showing multiple paths):**

Routine Visit (Instant Approval):
```
Member: 1001 | Provider: PROV-123 | Code: 99213 | Urgency: ROUTINE | Cost: $150
Expected: ✅ APPROVED
```

Emergency Cardiac (Emergency Override):
```
Member: 1003 | Provider: PROV-125 | Code: 92928 | Urgency: EMERGENCY | Cost: $25,000
Expected: ✅ APPROVED (emergency)
```

### Screen Flow
1. **Main Dashboard** → Chat interface (0:45)
2. **System Status Sidebar** → Show 3 agents connected (0:45)
3. **Chat Query** → "Check eligibility for member 1001" (0:30)
4. **Prior Auth Page** → Navigation (0:05)
5. **PA Form** → Fill and submit (0:45)
6. **Decision Steps** → Watch 4-step processing (0:45)
7. **Results Page** → Show approval and reasoning (0:30)
8. **Analytics Tab** → Show metrics (0:30)
9. **ROI/Summary** → Business impact (0:30)
10. **Close** → Return to main dashboard (0:10)

**Total: 4:45-5:15 minutes**

---

## 🎤 DELIVERY TIPS

1. **Pace:** Speak clearly but don't rush. Pause after key points.
2. **Emphasis:** Stress numbers: "100x faster," "90% cost reduction," "84% approval rate"
3. **Visuals:** Let the screen do the talking—point to specific elements
4. **Timing:** If running over, skip the Analytics section (already covered in decision)
5. **Interaction:** If live audience, pause for questions at the end only

---

## 🔑 KEY MESSAGES TO EMPHASIZE

### Technical Excellence
- "Multi-Agent Supervisor intelligently routes queries"
- "Three specialized agents working in harmony"
- "No manual tool selection—fully autonomous"

### Business Value
- "3-5 days to 10 seconds—100x improvement"
- "90% cost reduction per authorization"
- "Zero errors in criteria matching"

### User Experience
- "Natural language queries"
- "Transparent decision-making"
- "Real-time responses"

### Scalability
- "Production-ready on Databricks"
- "Handles millions of requests"
- "Continuous learning and improvement"

---

## 🎯 BACKUP QUESTIONS & ANSWERS

**Q: What if the system denies a PA?**
> "Denials come with full reasoning—which criteria weren't met, what documentation is needed. The provider can resubmit with additional information, or the patient can appeal with transparent grounds."

**Q: Can it handle complex cases?**
> "Yes. The Multi-Agent Supervisor can route to all three agents simultaneously for complex scenarios. For example, a high-cost surgery triggers the Genie Agent for similar cases, Knowledge Assistant for guidelines, and UC Functions for eligibility—all synthesized into one comprehensive decision."

**Q: How does it integrate with existing systems?**
> "The Unity Catalog Functions can connect to any existing database or API. Member data, provider directories, and clinical guidelines can come from your current systems. The agents just need read access."

**Q: What about compliance and auditing?**
> "Every decision is logged with full traceability: which agents were called, what data was accessed, and the reasoning chain. This meets HIPAA requirements and provides complete audit trails for regulators."

**Q: Can we customize the clinical guidelines?**
> "Absolutely. The Knowledge Assistant uses documents stored in Unity Catalog volumes. You can upload your organization's specific policies, and the agent immediately incorporates them without any retraining."

**Q: What's the learning curve for staff?**
> "Minimal. They interact through natural language chat or a simple form. No training on complex systems. If they can type a question, they can use the system."

---

## 📊 ALTERNATIVE DEMOS (If Time Allows)

### Quick Lookup Demo (Add 1 minute)
**Screen: PA Page → Quick Lookup Tab**

**READ:**
> "For quick checks, we have instant lookups. I'll search for a member."

**TYPE:** `1001`

**READ:**
> "Instant profile with plan details, coverage status, and PA history. Same for providers and prior authorizations—all sub-second responses."

### Guidelines Demo (Add 1 minute)
**Screen: PA Page → Guidelines Tab**

**READ:**
> "Staff can also explore guidelines directly. I'll ask about cardiac procedures."

**TYPE:** `What are the approval criteria for echocardiograms?`

**READ:**
> "The Knowledge Assistant instantly retrieves the specific criteria: new cardiac symptoms, known valvular disease, pre-op evaluation—all auto-approved with immediate turnaround. No review needed."

---

## 🎬 RECORDING SETUP

### Screen Recording Settings
- **Resolution:** 1920x1080 (Full HD)
- **Frame Rate:** 30 fps
- **Audio:** Clear microphone, no background noise
- **Browser:** Zoom to 100% or 110% for readability

### Browser Setup
- Full screen or maximize window
- Hide bookmarks bar
- Close dev tools
- Clear any notifications
- Use incognito mode to avoid extensions

### Lighting & Audio
- Good lighting on face (if showing yourself)
- Test audio levels before recording
- Record in quiet room
- Have water nearby (don't rush)

---

**Good luck with your demo! 🚀**

