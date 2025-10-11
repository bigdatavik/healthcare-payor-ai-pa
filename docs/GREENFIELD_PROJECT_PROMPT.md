# Greenfield Prompt: AI-Powered Healthcare Prior Authorization System

## The Problem

Healthcare providers in the United States submit millions of prior authorization (PA) requests annually to insurance payers. The current manual process:

- **Takes multiple business days** on average per request
- **Incurs substantial costs per request** in administrative overhead
- **Requires multiple staff**: intake clerk, clinical reviewer, data entry
- **Frustrates providers** who must wait to schedule patient care
- **Delays patient treatment** by days or weeks
- **Generates follow-up work**: a significant portion require additional documentation
- **Varies in quality**: Different reviewers make different decisions for identical cases
- **Lacks transparency**: Providers don't understand why requests are denied

**Total industry cost**: Billions of dollars annually in administrative expenses.

## The Opportunity

Recent advances make AI-powered automation feasible:

1. **Large Language Models** can understand clinical context and orchestrate complex workflows
2. **Vector Databases** enable semantic search of medical policies and guidelines
3. **Cloud Data Platforms** unify siloed healthcare data (members, claims, guidelines, policies)
4. **Governance Frameworks** ensure HIPAA compliance and audit trails

**But there's a catch**: Healthcare AI must be transparent, explainable, and maintain human oversight. Any solution must address legitimate concerns about "black box" decision-making.

## What I Need You to Build

**An AI-powered Real-Time Prior Authorization system that:**

### Primary Goals

1. **Speed**: Process routine PA requests in under 5 seconds (vs. multiple days manual)
2. **Quality**: Maintain or improve approval accuracy (target: 85%+ auto-approval for guideline-matching cases)
3. **Cost**: Substantially reduce per-PA cost through automation (target: 80%+ reduction)
4. **Transparency**: Every decision must be explainable with complete audit trail
5. **Compliance**: 100% HIPAA compliant with data lineage and access controls
6. **Human Oversight**: Complex cases must route to clinical reviewers, not auto-decide

### Key Requirements

#### 1. Intelligent Decision Making

The system should:
- Verify patient eligibility automatically
- Match procedures against clinical guidelines
- Analyze historical similar cases for consistency
- Search policy documents for edge cases
- Apply business rules (emergency override, high-cost review thresholds)
- Provide confidence scores with reasoning

**Decision categories:**
- **Auto-Approve**: Routine cases matching clear guidelines (target: 80-90%)
- **Route to Review**: High-cost, complex, or unclear cases (10-20%)
- **Emergency Override**: Life-threatening situations (immediate approval)

#### 2. Complete Transparency

Every decision must include:
- Natural language explanation of reasoning
- Which data sources were consulted
- Which guidelines or policies were applied
- Confidence score
- Complete audit trail (timestamps, user, data accessed)
- Data lineage (which specific records contributed)
- Override mechanism for authorized staff

**Example decision output:**
```
Decision: APPROVED
Confidence: 95%
Time: 2.8 seconds

Reasoning:
✓ Patient has active coverage (verified in member database)
✓ Procedure matches clinical guideline XYZ (version 3.2)
✓ 42 similar cases approved in last 90 days
✓ Cost $150 (below high-cost threshold $20,000)

Next Steps:
Provider can schedule appointment immediately.
Clinical reviewer can override within 72 hours if needed.
```

#### 3. Data Integration

The system needs access to:
- **Member data**: Eligibility, coverage, plan details
- **Clinical guidelines**: Medical necessity criteria, required documentation
- **Historical PAs**: Past decisions for pattern analysis
- **Policy documents**: Unstructured text (PDFs, manuals)
- **Provider data**: Network status, specialties

All data must be:
- Governed with role-based access controls
- Audited (who accessed what, when, why)
- Traceable (data lineage from source to decision)
- HIPAA compliant (encryption, column-level security)

#### 4. User Interface

**For Providers (submitting PAs):**
- Simple form: patient ID, procedure, diagnosis, urgency, clinical notes
- Real-time decision (seconds, not days)
- Clear explanation if denied
- Appeal/override process

**For Clinical Reviewers (handling complex cases):**
- Dashboard of PAs requiring review
- AI-prepared analysis (eligibility verified, guidelines matched, similar cases found)
- All data pre-gathered to make decision quickly
- Override capability for any auto-decision

**For Administrators:**
- Analytics dashboard (approval rates, decision times, costs)
- Audit trail search
- Business rule configuration
- Performance monitoring

#### 5. Business Rules (Configurable)

**Emergency Override:**
- If urgency = "EMERGENCY" → Immediate approval
- Retrospective review within 24 hours
- Protect patient safety over process

**High-Cost Review:**
- If estimated cost > $20,000 → Route to clinical reviewer
- AI prepares analysis but doesn't auto-decide
- Prevents inappropriate high-cost auto-approvals

**Guideline Match:**
- If clear guideline match + high confidence → Auto-approve
- Must have: active coverage + guideline matched + historical precedent

**Default:**
- When uncertain → Route to human review
- Err on side of human oversight

#### 6. Compliance & Governance

**HIPAA Requirements:**
- All PHI access logged with user attribution
- Encryption at rest and in transit
- Role-based access controls
- Column-level security for sensitive fields
- Audit reports for compliance reviews

**Regulatory Alignment:**
- CMS Interoperability Rule (72-hour response time)
- 21st Century Cures Act (electronic PA)
- State PA reform laws
- NCQA health plan accreditation

**Data Governance:**
- Complete data lineage (source → transformation → decision)
- Version control for guidelines and policies
- Change tracking for business rules
- Audit trail retention (7+ years)

### Technical Constraints

**Platform:** Use Databricks as the unified data and AI platform
- Leverage Unity Catalog for governance, access control, and lineage
- Use serverless compute for cost efficiency
- Integrate with existing healthcare data sources

**AI/ML:**
- Use large language models for understanding and orchestration
- Use vector embeddings for policy document search
- Use SQL analytics for historical pattern analysis
- Support multiple AI services (don't lock into one vendor)

**Integration:**
- Must integrate with existing provider portals (REST APIs)
- Must connect to payer's data warehouse/lake
- Must support standard healthcare formats (HL7, FHIR)

**Performance:**
- <5 seconds for auto-approved routine cases
- <4 hours for cases requiring human review
- Support 1000+ concurrent PA requests
- 99.9% uptime

**Deployment:**
- Deploy on cloud (AWS, Azure, or GCP via Databricks)
- Support both development and production environments
- Enable continuous deployment
- Include monitoring and alerting

## Success Criteria

After implementation, the system should achieve:

### Operational Metrics
- ⏱️ **<5 seconds** average decision time for auto-approved cases
- 🎯 **>85% auto-approval rate** for routine guideline-matching cases
- 👥 **<30 minutes** clinical reviewer time for complex cases (vs. 45-60 min)
- 📊 **100% audit compliance** with complete lineage
- 💰 **>$35 savings per PA** vs. manual process

### Quality Metrics
- ✅ **>90% provider satisfaction** (faster turnaround)
- 🔒 **Zero HIPAA violations**
- 📈 **Improved approval rate** vs. manual baseline (fewer inappropriate denials)
- 🎯 **<5% override rate** (AI decisions rarely need reversal)
- ⚖️ **Consistent decisions** (same inputs → same outputs, eliminating reviewer variation)

### Business Impact
- 💵 **ROI > 500%** in first year
- 📉 **80% reduction** in administrative burden
- 🏥 **50% reduction** in provider phone calls about PA status
- 😊 **20%+ improvement** in patient satisfaction (faster care access)

## What I'm NOT Looking For

Please avoid:

❌ **"Black box" AI** that can't explain decisions
❌ **AI that replaces clinical judgment** for complex cases
❌ **Systems without audit trails** or data lineage
❌ **Hardcoded business rules** that can't be updated
❌ **Vendor lock-in** to specific AI models
❌ **Insufficient error handling** or edge case management
❌ **Poor user experience** (confusing interfaces, jargon)
❌ **Ignoring HIPAA/compliance** requirements

## Example Use Cases

To validate your solution, it should handle these scenarios correctly:

### Scenario 1: Routine Office Visit
- **Input**: Patient with active coverage needs routine office visit (CPT 99213)
- **Expected**: Auto-approve in <3 seconds
- **Reasoning**: Active coverage verified, matches guideline, historical precedent

### Scenario 2: High-Cost Surgery
- **Input**: Patient needs $45,000 knee replacement surgery
- **Expected**: Route to clinical reviewer same day
- **Reasoning**: Cost exceeds threshold, AI prepares analysis but human decides

### Scenario 3: Emergency Cardiac Procedure
- **Input**: Patient having heart attack needs emergency stent placement
- **Expected**: Immediate auto-approval (<2 seconds)
- **Reasoning**: Emergency override, life-threatening, retrospective review

### Scenario 4: Unclear/Missing Information
- **Input**: PA request with incomplete clinical notes
- **Expected**: Request additional information from provider
- **Reasoning**: Insufficient data to make decision, don't default to denial

### Scenario 5: Policy Edge Case
- **Input**: Rare procedure not in standard guidelines
- **Expected**: Route to reviewer with relevant policy excerpts
- **Reasoning**: AI finds related policies via semantic search, human interprets

## Design Principles

As you architect this system, follow these principles:

1. **Transparency Over Speed**: If forced to choose, choose explainability
2. **Human Oversight**: AI augments, doesn't replace, clinical judgment
3. **Governance First**: Build HIPAA compliance in, don't bolt it on
4. **Fail Safely**: When uncertain, route to human review
5. **Patient-Centered**: Optimize for patient access to care, not denial rates
6. **Provider-Friendly**: Reduce administrative burden, respect their time
7. **Auditable**: Every decision, every data access, must be logged
8. **Maintainable**: Others must be able to understand and modify your code
9. **Scalable**: Design for 10x growth in volume
10. **Resilient**: Gracefully handle failures, don't crash on edge cases

## Deliverables

I expect:

### Phase 1: Foundation (Week 1)
- [ ] Data model design (tables, relationships)
- [ ] Sample data (synthetic, HIPAA-safe)
- [ ] Core data access functions
- [ ] Basic eligibility checking

### Phase 2: Intelligence (Week 2)
- [ ] AI orchestration framework
- [ ] Guideline matching logic
- [ ] Historical pattern analysis
- [ ] Policy document search
- [ ] Decision engine with business rules

### Phase 3: User Interface (Week 3)
- [ ] Provider portal for PA submission
- [ ] Reviewer dashboard for complex cases
- [ ] Admin analytics dashboard
- [ ] Real-time decision display

### Phase 4: Production Ready (Week 4)
- [ ] Complete test suite
- [ ] Documentation
- [ ] Deployment automation
- [ ] Monitoring and alerting
- [ ] Performance tuning

### Final Deliverables
- [ ] Working system (demo-able)
- [ ] Source code (well-documented)
- [ ] Architecture documentation
- [ ] Deployment guide
- [ ] Test suite with >80% coverage
- [ ] User guides (provider, reviewer, admin)
- [ ] Compliance documentation (HIPAA checklist, audit specs)

## Technical Guidance (Optional)

If you need direction on architecture:

**Consider:**
- Using Unity Catalog Functions for reusable business logic
- Model Context Protocol (MCP) for AI tool integration
- LangChain or similar for agent orchestration
- Streamlit or similar for rapid UI development
- Vector databases for policy document search
- Databricks SQL for analytics

**But feel free to propose alternatives if you have better ideas!**

The key is meeting the requirements (speed, quality, transparency, compliance), not using specific technologies.

## Budget & Timeline

**Timeline:** 4-6 weeks to production-ready MVP
**Resources:** 
- 1-2 developers (full-time)
- Access to Databricks workspace
- Healthcare SME for business rules validation (part-time)

**Infrastructure costs:** <$500/month for MVP (serverless scaling)

## Questions to Answer in Your Proposal

Before you start coding, please provide:

1. **Architecture Overview**: How will you structure the system?
2. **Data Model**: What tables/entities do you need?
3. **AI Strategy**: Which AI services will you use and why?
4. **Integration Plan**: How will it connect to existing systems?
5. **Compliance Approach**: How will you ensure HIPAA compliance?
6. **Testing Strategy**: How will you validate it works correctly?
7. **Risks**: What could go wrong and how will you mitigate?

## Getting Started

Once you understand the requirements:

1. **Ask clarifying questions** - Don't assume, confirm
2. **Propose architecture** - Get alignment before coding
3. **Build incrementally** - Weekly milestones
4. **Show, don't tell** - Working demos > presentations
5. **Document as you go** - Future developers will thank you

## Final Note

This is a critical system that affects patient care. Quality, transparency, and compliance are non-negotiable. But within those constraints, I want you to be creative and propose the best technical solution you can envision.

**The goal isn't to follow a specific blueprint - it's to solve the problem effectively.**

Good luck! 🚀

---

## TL;DR - Essential Requirements

**Problem:** Prior authorization takes multiple days, incurs substantial costs per request, frustrates everyone

**Solution:** AI-powered system that:
- Processes routine PAs in <5 seconds
- Auto-approves 85%+ of guideline-matching cases
- Routes complex/high-cost cases to human reviewers
- Provides complete transparency and audit trails
- Maintains 100% HIPAA compliance
- Reduces costs by 80%+

**Key Principles:**
1. Transparency (every decision explainable)
2. Human oversight (AI assists, doesn't replace)
3. Governance first (HIPAA, audit trails built-in)
4. Patient-centered (optimize for care access)

**Success Metrics:**
- <5s decision time for routine cases
- >85% auto-approval rate
- >$35 savings per PA
- 100% audit compliance
- Zero HIPAA violations

**Timeline:** 4-6 weeks to MVP

**Technologies:** Databricks platform (Unity Catalog, LLMs, vector search, SQL analytics)

**Deliverables:** Working system + documentation + tests + deployment automation

---

**Now go build it!** 🎯

