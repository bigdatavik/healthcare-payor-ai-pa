# Master Prompt: Real-Time Prior Authorization System Rebuild

## Project Overview

Build a production-ready Real-Time Prior Authorization (RTPA) system for healthcare payers using Databricks platform with AI agent orchestration. The system must process prior authorization requests in under 5 seconds with complete audit trails, HIPAA compliance, and explainable AI decisions.

## Core Requirements

### 1. Architecture & Technology Stack

**Platform:** Databricks Lakehouse with Unity Catalog governance

**Components:**
- **Unity Catalog Functions**: 8 serverless SQL/Python functions for PA business logic
- **Genie**: Natural language analytics for historical data queries
- **Knowledge Assistant**: Vector search for clinical guidelines and policies
- **Model Context Protocol (MCP)**: Universal interface for AI agent tool orchestration
- **LangChain**: Agent framework for tool coordination
- **Streamlit**: Web UI for provider portal and admin dashboard

**Infrastructure:**
- Python 3.11+
- Databricks SDK
- OpenAI-compatible LLM endpoints via Databricks serving
- Unity Catalog for data governance and lineage

### 2. Data Model

Create Unity Catalog structure:

**Catalog:** `rtpa_catalog`
**Schema:** `payor_pa`

**Tables (with sample data for 20+ members, 50+ PAs):**

```sql
-- Members table
members (
    member_id STRING,
    member_name STRING,
    date_of_birth DATE,
    plan_type STRING,          -- 'PPO', 'HMO', 'Medicare'
    plan_status STRING,        -- 'ACTIVE', 'INACTIVE', 'PENDING'
    coverage_effective_date DATE,
    coverage_termination_date DATE
)

-- Prior Authorizations table
prior_authorizations (
    pa_id STRING,              -- 'PA-001', 'PA-002', etc.
    member_id STRING,
    provider_id STRING,
    procedure_code STRING,     -- CPT codes: '99213', '27447', etc.
    procedure_description STRING,
    diagnosis_code STRING,     -- ICD-10 codes
    requested_date TIMESTAMP,
    decision STRING,           -- 'APPROVED', 'DENIED', 'PENDING_REVIEW'
    decision_date TIMESTAMP,
    urgency STRING,            -- 'ROUTINE', 'STANDARD', 'URGENT', 'EMERGENCY'
    estimated_cost DECIMAL,
    status STRING,             -- 'APPROVED', 'PENDING_REVIEW', 'DENIED'
    clinical_notes STRING,
    decision_reasoning STRING
)

-- Clinical Guidelines table
clinical_guidelines (
    guideline_id STRING,       -- 'G-2024-ORTHO-001'
    procedure_code STRING,
    procedure_name STRING,
    medical_necessity_criteria STRING,
    pre_authorization_required BOOLEAN,
    documentation_requirements STRING,
    version STRING,
    effective_date DATE
)

-- Additional tables: providers, claims, policies
```

### 3. Unity Catalog Functions

Create 8 serverless functions:

**Core Functions:**

```sql
1. check_pa_eligibility(member_id, service_date)
   - Returns: is_eligible, plan_type, coverage_status, message
   - Logic: Check if member has active coverage on service date

2. get_clinical_guideline(procedure_code)
   - Returns: guideline details, medical necessity criteria
   - Logic: Retrieve structured guideline for procedure

3. get_similar_pa_cases(procedure_code, limit)
   - Returns: historical PA cases with same procedure
   - Logic: Find recent approved/denied cases for pattern analysis

4. get_pa_analytics(start_date, end_date)
   - Returns: aggregated metrics (approval rate, avg time, costs)
   - Logic: Calculate PA statistics for date range

5. submit_pa_request(pa_details JSON)
   - Returns: pa_id, confirmation
   - Logic: Insert new PA record with audit trail

6. lookup_member(member_id)
   - Returns: complete member information
   - Logic: Retrieve member demographics and coverage

7. lookup_claims(member_id)
   - Returns: PA history for member
   - Logic: Get all PAs for specific member

8. update_pa_decision(pa_id, decision, reasoning)
   - Returns: success confirmation
   - Logic: Update PA decision with audit trail
```

### 4. MCP Client Implementation

Create 3 MCP clients with LangChain tool wrappers:

**mcp_uc_functions_client.py:**
- Class: `UCFunctionsMCPClient`
- Methods for each UC function
- Error handling and retry logic
- Returns: `{"success": bool, "result": data, "tool_used": string}`
- Tool wrappers: `create_uc_functions_tools_for_langchain()`

**mcp_genie_client.py:**
- Class: `GenieMCPClient`
- Method: `query_genie(natural_language_query)`
- Converts NL to SQL, executes on Unity Catalog
- Returns: Formatted results or error message
- Tool wrapper: `create_genie_tool_for_langchain()`

**mcp_knowledge_assistant_client.py:**
- Class: `KnowledgeAssistantMCPClient`
- Method: `query_knowledge(question)`
- Vector search on policy documents
- Returns: Answer with source citations
- Tool wrapper: `create_knowledge_assistant_tool_for_langchain()`

### 5. AI Agent Architecture

**Main Agent Class:**

```python
class EnhancedHealthcarePayorAgentMCP:
    def __init__(self):
        # Initialize all MCP clients
        self.genie_client = get_genie_mcp_client()
        self.uc_functions_client = get_uc_functions_mcp_client()
        self.knowledge_assistant_client = get_knowledge_assistant_mcp_client()
        
        # Setup tools from MCP clients
        self.tools = []
        self.tools.append(create_genie_tool_for_langchain(self.genie_client))
        self.tools.extend(create_uc_functions_tools_for_langchain(self.uc_functions_client))
        self.tools.append(create_knowledge_assistant_tool_for_langchain(self.knowledge_assistant_client))
        
        # Initialize LLM client
        self.llm_client = workspace_client.serving_endpoints.get_open_ai_client()
        
        # Create tool mapping for orchestration
        self.tool_map = {tool.name: tool for tool in self.tools}
        
        # Initialize conversation memory
        self.memory = []
    
    def chat(self, user_input: str) -> str:
        """
        Process user query with tool orchestration
        - Convert tools to OpenAI function calling format
        - Let LLM decide which tools to use
        - Execute tool calls
        - Return natural language response with audit trail
        """
        # Implementation details in code
```

### 6. Prior Authorization Decision Logic

**Business Rules:**

```python
def process_pa_request(pa_data):
    """
    Main PA decision engine with explicit rules:
    
    Rule 1: EMERGENCY OVERRIDE
    - If urgency == "EMERGENCY" → AUTO-APPROVE (2-3 seconds)
    - Retrospective review within 24 hours
    
    Rule 2: HIGH-COST THRESHOLD
    - If estimated_cost > $20,000 → ROUTE TO CLINICAL REVIEWER
    - AI prepares analysis for human decision
    
    Rule 3: GUIDELINE MATCH + HIGH CONFIDENCE
    - If clinical guideline matches AND confidence > 90% → AUTO-APPROVE
    - Based on: eligibility verified, guideline matched, similar cases approved
    
    Rule 4: DEFAULT TO HUMAN REVIEW
    - All other cases → PENDING_REVIEW with context
    
    Always include:
    - Complete audit trail (timestamps, data accessed)
    - Natural language reasoning
    - Data lineage (which records contributed)
    - Confidence score
    - Override mechanism for authorized users
    """
```

**Decision Output Format:**

```python
{
    "decision": "APPROVED",  # or "PENDING_REVIEW", "DENIED"
    "confidence": 95,
    "processing_time_seconds": 2.8,
    "reasoning": "Approved based on active coverage, matching clinical guideline...",
    "data_accessed": ["members", "clinical_guidelines", "prior_authorizations"],
    "audit_trail": [
        {"timestamp": "2024-10-10 14:23:01", "action": "eligibility_check", "result": "eligible"},
        {"timestamp": "2024-10-10 14:23:02", "action": "guideline_match", "result": "matched"},
        # ... complete log
    ],
    "next_steps": "Provider notified. Patient can schedule appointment."
}
```

### 7. Streamlit UI Requirements

**Main Application: enhanced_healthcare_payor_app_mcp.py**

**Pages:**

1. **Main Page: Chat Assistant**
   - Conversational interface with agent
   - Copyable example questions (expandable section above search)
   - Categories: Member Queries, Claims Queries, Analytics Queries
   - Chat history display (newest first)
   - MCP status sidebar (Genie, UC Functions, Knowledge Assistant connection status)

2. **Prior Authorization Page (pages/02_🏥_Prior_Authorization.py)**
   - **Tab 1: Submit PA**
     - Quick test examples (3 scenarios: routine, high-cost, emergency)
     - PA submission form (member ID, provider ID, procedure, diagnosis, urgency, cost, notes)
     - Real-time decision display with badges
     - Next steps guidance
     - Decision reasoning with audit trail
   
   - **Tab 2: Analytics**
     - Date range selector with presets
     - Key metrics: approval rate, avg decision time, total PAs, auto-approval rate
     - Decision breakdown (approved/pending/denied percentages)
     - Cost savings display
     - Performance metrics
     - Plotly visualizations (pie chart, gauge chart)
     - Insights and trends
   
   - **Tab 3: PA Lookup & Search**
     - **Quick Lookup (Fast):** Direct UC Functions member ID search
     - **AI Search (Flexible):** Natural language queries using agent.chat()
     - Copyable example questions in expandable sections
     - Results displayed in formatted tables with CSV export
     - Color-coded status indicators
     - Member information expandable section

**UI Design Principles:**
- Clean, professional healthcare aesthetic
- Clear status indicators (✅ ❌ ⏸️)
- Color coding: Green (approved), Yellow (pending), Red (denied)
- Copyable code blocks for example queries
- Expandable sections to save space
- Real-time feedback and loading states

### 8. Configuration

**config.py:**

```python
# Databricks Configuration
DATABRICKS_PROFILE = "your-profile"  # or "auto-detect"
WORKSPACE_HOSTNAME = "your-workspace.cloud.databricks.com"

# Unity Catalog Configuration
CATALOG_NAME = "rtpa_catalog"
SCHEMA_NAME = "payor_pa"

# MCP Server Configuration
GENIE_SPACE_ID = "your-genie-space-id"
KNOWLEDGE_ASSISTANT_ENDPOINT_ID = "your-ka-endpoint-id"

# AI Model Configuration
AI_MODEL_NAME = "databricks-meta-llama-3-1-70b-instruct"  # or your deployed model

# Business Rules Configuration
HIGH_COST_THRESHOLD = 20000  # $20K triggers review
AUTO_APPROVAL_CONFIDENCE_THRESHOLD = 90  # 90% confidence required
EMERGENCY_PROCEDURES = ["92928", "36556"]  # Auto-approve codes

# Validation function
def validate_config():
    """Validate all required configuration is set"""
    # Check for required values
```

### 9. Governance & Compliance Requirements

**Must Implement:**

1. **HIPAA Compliance:**
   - Column-level security in Unity Catalog
   - All data access logged with user attribution
   - Encryption at rest and in transit
   - Role-based access controls

2. **Audit Trail:**
   - Every PA decision must log:
     - Timestamp of each action
     - User who initiated request
     - Data sources accessed
     - Tools invoked
     - Decision reasoning
     - Override history if applicable

3. **Data Lineage:**
   - Unity Catalog automatically tracks lineage
   - Show which specific records contributed to each decision
   - Traceable from source tables → functions → decisions

4. **Explainability:**
   - Natural language explanation for every decision
   - Cite specific clinical guidelines with version numbers
   - Reference similar historical cases
   - Include confidence scores
   - Provide override instructions

### 10. Testing Requirements

**test_pa_tools.py:**

Create comprehensive test suite:

```python
class TestPATools:
    def test_uc_functions(self):
        # Test each UC function with valid inputs
        # Verify success responses and data format
        
    def test_knowledge_assistant(self):
        # Test policy queries
        # Verify responses and citations
        
    def test_genie_analytics(self):
        # Test natural language queries
        # Verify SQL generation and results
        
    def test_end_to_end_pa_flow(self):
        # Submit PA request
        # Verify decision logic
        # Check audit trail completeness
        
    def run_all_tests(self):
        # Execute full test suite
        # Report pass/fail for each component
```

### 11. Sample Data Requirements

**Synthetic Healthcare Data (No Real PHI):**

- **20 Members** with varied plans (PPO, HMO, Medicare)
- **50+ Prior Authorizations** covering scenarios:
  - Routine office visits (low cost, clear guidelines)
  - High-cost surgeries (>$20K, require review)
  - Emergency procedures (immediate approval needed)
  - Denied cases (missing documentation, coverage issues)
  - Pending review cases (complex, need clinical judgment)

- **10+ Clinical Guidelines** for common procedures:
  - Office visits (99213, 99214)
  - Imaging (MRI, CT scans)
  - Orthopedic procedures (knee replacement 27447)
  - Cardiac procedures (stents, catheterization)

- **Policy Documents** for Knowledge Assistant:
  - Prior authorization requirements
  - Medical necessity criteria
  - Emergency procedure protocols
  - High-cost procedure policies

### 12. Deployment Requirements

**Local Development:**
```bash
pip install -r requirements.txt
streamlit run enhanced_healthcare_payor_app_mcp.py
```

**Databricks Apps Deployment:**
- Package as Databricks App
- Deploy via databricks.yml configuration
- Automatic scaling and monitoring

**Production Considerations:**
- Environment-specific configuration
- Secrets management for credentials
- Monitoring and alerting
- Backup and disaster recovery
- Load testing for scale

### 13. Documentation Requirements

**Must Include:**

1. **README.md:**
   - Project overview
   - Quick start guide
   - Architecture diagram
   - Setup instructions
   - Configuration guide
   - Testing procedures

2. **Technical Documentation:**
   - Unity Catalog setup notebook
   - UC Functions definitions with examples
   - MCP client API documentation
   - Agent orchestration flow
   - Business rules documentation

3. **User Guides:**
   - Provider portal guide
   - Admin dashboard guide
   - PA submission process
   - How to interpret decisions

4. **Compliance Documentation:**
   - HIPAA compliance checklist
   - Audit trail specifications
   - Data lineage documentation
   - Override procedures

### 14. Key Performance Targets

**System must achieve:**

- ⏱️ **<3 seconds** average decision time for auto-approved PAs
- 🎯 **>85% auto-approval rate** for routine cases matching guidelines
- 📊 **100% audit compliance** with complete lineage
- 🔒 **Zero HIPAA violations** through Unity Catalog controls
- 💰 **>$35 cost savings per PA** vs. manual process
- 👥 **<30 minutes** clinical reviewer time for complex cases (vs. 45-60 minutes)

### 15. Success Criteria

**Project is complete when:**

✅ All 8 UC Functions created and tested
✅ All 3 MCP clients implemented with tool wrappers
✅ AI agent successfully orchestrates multi-tool queries
✅ Streamlit UI provides complete PA workflow
✅ Sample data loaded and accessible
✅ Test suite passes all scenarios
✅ Documentation complete
✅ Deployment successful on Databricks
✅ Audit trails capture all required information
✅ HIPAA compliance validated

## Additional Considerations

### Code Quality Standards
- Type hints for all functions
- Docstrings for all classes and methods
- Error handling with specific exceptions
- Logging at appropriate levels
- Clean code principles (DRY, SOLID)

### Security Requirements
- No hardcoded credentials
- Environment variables for secrets
- Principle of least privilege
- Input validation and sanitization
- SQL injection prevention

### Scalability Considerations
- Serverless UC Functions scale automatically
- MCP clients handle connection pooling
- Agent memory management for long conversations
- Database query optimization
- Caching for frequently accessed data

## Final Output Structure

```
hospital_ai_system/
├── config.py                                    # Configuration
├── enhanced_healthcare_payor_app_mcp.py        # Main Streamlit app
├── mcp_genie_client.py                         # Genie MCP client
├── mcp_uc_functions_client.py                  # UC Functions MCP client
├── mcp_knowledge_assistant_client.py           # Knowledge Assistant client
├── test_pa_tools.py                            # Test suite
├── requirements.txt                            # Python dependencies
├── databricks.yml                              # Databricks App config
├── README.md                                   # Project documentation
├── pages/
│   └── 02_🏥_Prior_Authorization.py           # PA page
├── notebooks/
│   ├── define_rtpa_uc_tables_and_functions.ipynb  # UC setup
│   └── define_uc_tools_payor.ipynb            # UC Functions definitions
├── data/
│   ├── clinical_guidelines_sample.csv         # Sample guidelines
│   └── prior_authorizations_sample.csv        # Sample PAs
└── docs/
    ├── RTPA_IMPLEMENTATION_GUIDE.md           # Implementation guide
    ├── UC_FUNCTIONS_SETUP.md                  # UC Functions guide
    └── DATABRICKS_BLOG_PA_AGENTS.md           # Technical blog post
```

## Implementation Priority Order

1. **Phase 1: Foundation (Week 1)**
   - Setup Unity Catalog structure
   - Create sample data
   - Implement 8 UC Functions
   - Test UC Functions directly

2. **Phase 2: MCP Integration (Week 2)**
   - Implement 3 MCP clients
   - Create LangChain tool wrappers
   - Build agent orchestration
   - Test agent with simple queries

3. **Phase 3: UI & PA Logic (Week 3)**
   - Build main Streamlit app
   - Implement PA submission page
   - Add PA decision logic with business rules
   - Create analytics dashboard

4. **Phase 4: Polish & Deploy (Week 4)**
   - Add PA lookup & search
   - Complete test suite
   - Write documentation
   - Deploy to Databricks Apps
   - Conduct end-to-end testing

## Success Validation

After implementation, validate:

1. **Functional Testing:**
   - Submit each test scenario (routine, high-cost, emergency)
   - Verify decision logic follows business rules
   - Check audit trails are complete
   - Validate override mechanisms work

2. **Performance Testing:**
   - Measure decision times
   - Check auto-approval rates
   - Validate query response times
   - Test with concurrent requests

3. **Compliance Testing:**
   - Verify HIPAA controls
   - Check audit logs
   - Validate data lineage
   - Test access controls

4. **User Acceptance:**
   - Provider can submit PAs easily
   - Decisions are clear and explainable
   - Analytics provide valuable insights
   - Search functionality is intuitive

---

## TL;DR - Essential Prompt

If you need a shorter version:

**"Build a real-time prior authorization system on Databricks with:**
- **8 Unity Catalog Functions** for PA business logic
- **3 MCP clients** (Genie, UC Functions, Knowledge Assistant)
- **AI agent orchestration** using LangChain with function calling
- **Streamlit UI** with PA submission, analytics, and search
- **Complete governance**: audit trails, data lineage, HIPAA compliance
- **Business rules**: Emergency override, high-cost review, guideline-based auto-approval
- **Sample healthcare data** (synthetic, no real PHI)
- **Processing time**: <3 seconds for routine PAs, same-day for complex cases
- **Explainable AI**: Natural language reasoning, cited sources, override capability

**Result**: Production-ready healthcare PA automation with transparency and human oversight."**

---

**Use this prompt to rebuild the entire system from scratch with confidence that you'll capture all essential requirements and architecture decisions.**

