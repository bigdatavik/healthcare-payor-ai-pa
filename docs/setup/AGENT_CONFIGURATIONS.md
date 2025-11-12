# Agent Configuration Descriptions

**Document Purpose:** Reference guide for configuring Databricks AI agents (Knowledge Assistant, Genie Space, Multi-Agent Supervisor) with proper descriptions and content definitions.

**Last Updated:** November 11, 2025

---

## 1. Knowledge Assistant Configuration

### Agent Name
```
knowledge-assistant-prior-auth
```

### Description
```
Answer questions about prior authorization clinical guidelines, medical necessity criteria, policies and procedures for healthcare services. Can provide information on approval requirements, turnaround times, and coverage criteria for imaging, surgeries, cardiac procedures, gastroenterology, mental health services, specialty pharmacy, and other medical services.
```

### Knowledge Source Configuration

**Type:** UC Files

**Source Path:** `/volumes/rtpa_catalog_poc_vik/payor_pa/rtpa_knowledge/`

**Name:** `rtpa-files`

**Describe the content:**
```
Comprehensive prior authorization documentation including: clinical guidelines with medical necessity criteria for advanced imaging (MRI, CT), orthopedic surgeries (knee/hip replacement, arthroscopy), cardiac procedures (echocardiogram, stress tests, angioplasty), gastroenterology (endoscopy, colonoscopy), wound care, mental health services, specialty pharmacy/biologics, sleep studies, and obstetric imaging. Also contains PA policies and procedures covering services requiring authorization, turnaround times (standard/urgent/emergency), decision categories (approved/denied/pending), appeal processes, medical necessity definitions, and emergency protocols. Guidelines specify auto-approval criteria, review requirements, and clinical documentation needed for each procedure type.
```

### Source Files
- `data/pa_clinical_guidelines.txt` - 367 lines of clinical criteria
- `data/pa_policies_procedures.txt` - 110 lines of PA policies

---

## 2. Genie Space Agent Configuration

### Agent Name
```
agent-payer-rtpa
```

### Genie Space
```
payer_rtpa
```

### Describe the content
```
Real-time prior authorization data analytics agent with access to five integrated tables: clinical_guidelines (medical necessity criteria and approval rules), pa_decision_log (authorization decision tracking with review times and statuses), pa_members (member/patient information and plan details), pa_providers (healthcare provider directory), and prior_authorizations (complete authorization request history with decisions, timestamps, and clinical details). Can answer questions about authorization metrics, decision patterns, review times, plan statuses, procedure categories, provider analytics, and operational performance. Supports ad-hoc queries for reporting, trend analysis, and operational insights across the prior authorization workflow.
```

### Data Tables
1. **clinical_guidelines** - Medical necessity criteria and approval rules
2. **pa_decision_log** - Authorization decision tracking with review times and statuses
3. **pa_members** - Member/patient information and plan details
4. **pa_providers** - Healthcare provider directory
5. **prior_authorizations** - Complete authorization request history with decisions, timestamps, and clinical details

### Sample Queries (from Genie Space)
- What are the various plan statuses in the member data?
- What is the minimum and maximum review time in seconds recorded in the PA decision log?
- What are the categories of procedures in the clinical guidelines?
- What is the average decision time in seconds for prior authorizations?
- What are the different decision statuses recorded in the prior authorizations?

---

## 3. Multi-Agent Supervisor Configuration

### Supervisor Name
```
multi-agent-prior-auth
```

### Description
```
Intelligent healthcare prior authorization assistant that coordinates between three specialized agents: (1) Unity Catalog Functions for real-time PA operations including eligibility checks, guideline lookups, and case similarity analysis; (2) Genie Space analytics agent with access to 5 PA data tables (clinical_guidelines, pa_decision_log, pa_members, pa_providers, prior_authorizations) for metrics, trends, and historical analysis; (3) Knowledge Assistant with comprehensive PA policies, procedures, medical necessity criteria, turnaround times, approval requirements, and clinical guidelines for imaging, surgeries, cardiac procedures, gastroenterology, mental health, specialty pharmacy, and emergency protocols. Automatically selects the appropriate tool based on the query—whether checking eligibility, retrieving guidelines, analyzing PA metrics, finding similar cases, or answering policy questions. Provides instant responses for PA decision support, operational analytics, and clinical documentation requirements across the entire prior authorization workflow.
```

### Configured Agents (3)
1. **Genie Space Agent** (`agent-payer-rtpa`) - Analytics and data queries
2. **Knowledge Assistant** (`knowledge-assistant-prior-auth`) - Guidelines and policies
3. **Unity Catalog Functions** - Operational PA tools (8 functions)

### Unity Catalog Functions (8 Tools)
The Multi-Agent Supervisor can invoke these UC Functions:

1. **check_pa_eligibility** - Verify member coverage and eligibility
2. **get_clinical_guideline** - Retrieve procedure-specific guidelines
3. **get_similar_pa_cases** - Find historical similar cases
4. **lookup_member** - Member information lookup
5. **lookup_provider** - Provider information lookup
6. **lookup_prior_auth** - PA record lookup
7. **submit_pa_request** - Create new PA request
8. **get_pa_analytics** - Calculate PA metrics

---

## 4. Configuration References

### Databricks Workspace Configuration

**Catalog:** `rtpa_catalog_poc_vik`
**Schema:** `payor_pa`
**UC Volume:** `rtpa_knowledge`

### MAS Endpoint (from config.py)
```python
MAS_ENDPOINT_NAME = "mas-0d37ae7e-endpoint"
MAS_MODEL_NAME = "mas-0d37ae7e-endpoint"
```

---

## 5. Agent Orchestration Flow

```
User Query
    ↓
Multi-Agent Supervisor
    ↓
    ├─→ [Policy/Guideline Question?] → Knowledge Assistant
    ├─→ [Analytics/Metrics Query?] → Genie Space Agent
    └─→ [PA Operation/Lookup?] → Unity Catalog Functions
    ↓
Unified Response
```

---

## 6. Usage Examples

### Knowledge Assistant Queries
```
- What are the clinical guidelines for MRI knee (CPT 73721)?
- What procedures require prior authorization?
- What are PA turnaround time standards?
- What are the approval criteria for total knee replacement?
```

### Genie Space Analytics Queries
```
- What's the overall PA approval rate?
- Show me PA analytics for October 2024
- What's the average PA decision time?
- Show me the top 5 procedures by PA volume
```

### UC Functions Operations
```
- Check eligibility for member 1001
- Get clinical guideline for CPT code 73721
- Find similar PA cases for procedure code 27447
- Submit PA request for member 1001
```

---

## 7. Key Features by Agent

### Knowledge Assistant
- ✅ 367 lines of clinical guidelines
- ✅ Medical necessity criteria for 15+ procedure categories
- ✅ Auto-approval criteria
- ✅ Turnaround time policies
- ✅ Appeal processes

### Genie Space Agent
- ✅ 5 integrated data tables
- ✅ Real-time analytics
- ✅ Historical trend analysis
- ✅ Operational metrics
- ✅ Ad-hoc SQL queries via natural language

### Multi-Agent Supervisor
- ✅ Automatic tool selection
- ✅ Unified conversation history
- ✅ Natural language queries
- ✅ 8 UC Functions + Genie + Knowledge Assistant
- ✅ Single endpoint orchestration

---

## 8. Testing & Validation

### Test Multi-Agent Supervisor
```bash
python tests/test_production_readiness.py
# Expected: 9/9 tests passing
```

### Test MAS Connection
```bash
python -c "from mcp_mas_client import get_mas_client; print(get_mas_client().get_health_status())"
# Expected: healthy
```

### Test Individual Components
```bash
python test_pa_tools.py
# Tests all UC Functions
```

---

## 9. Documentation References

- **MAS Integration:** `docs/MAS_INTEGRATION_PLAN.md`
- **Quick Reference:** `docs/PA_QUICK_REFERENCE.md`
- **Testing Guide:** `docs/TESTING.md`
- **Demo Examples:** `docs/PA_DEMO_EXAMPLES.md`

---

## 10. Configuration Checklist

When setting up agents in Databricks, ensure:

- [ ] Knowledge Assistant created with UC Files source
- [ ] Genie Space created with 5 tables connected
- [ ] UC Functions deployed in the catalog/schema
- [ ] Multi-Agent Supervisor created with all 3 agents
- [ ] MAS endpoint deployed and accessible
- [ ] Configuration updated in `config.py`
- [ ] All tests passing (9/9)

---

## Notes

- **Architecture:** Simplified from 3 separate MCP clients to 1 unified MAS orchestrator
- **Version:** System 3.0 (MAS-enabled)
- **Performance:** <10 seconds vs 3-5 days (100x faster)
- **Cost:** ~$5 vs $40-50 per PA (90% reduction)
- **Approval Rate:** 84% (healthy benchmark)

---

**For questions or updates, refer to the main README.md or contact the project maintainer.**

