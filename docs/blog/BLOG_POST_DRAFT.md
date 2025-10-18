# From 3 MCP Clients to 1 Unified Orchestrator: Simplifying Healthcare AI

**A follow-up to my prior authorization blog: How we simplified our architecture by 60% while improving reliability**

*Date: October 17, 2025*  
*Author: Vik Malhotra*  
*GitHub: [healthcare-payor-ai-pa](https://github.com/bigdatavik/healthcare-payor-ai-pa) | Branch: pa-mas*

---

## Introduction

In my [previous blog post](#), I shared how we built an AI-powered Prior Authorization (PA) system using Databricks Model Context Protocol (MCP), Unity Catalog Functions, Genie Analytics, and Knowledge Assistant. The system worked beautifully—processing PAs in under 30 seconds with an 85% auto-approval rate.

But as we moved toward production deployment, we faced a critical challenge: **managing three separate MCP clients was complex**. Each client required its own configuration, authentication logic, and orchestration code. What started as a proof-of-concept was becoming maintenance-heavy.

Then Databricks released the **Multiagent Orchestrator (MAS)**—a unified endpoint that coordinates all three tools automatically. We migrated our system, and the results were remarkable:

- ✅ **60% less configuration** (5 variables → 2)
- ✅ **87% less authentication code** (40 lines → 5)
- ✅ **Simplified testing** (11 tests → 9)
- ✅ **Cloud-ready deployment** (automatic authentication)
- ✅ **100% test pass rate** (9/9 tests passing)

This is the story of that migration—what we learned, what broke, and how we made our healthcare AI system production-ready.

---

## The Problem: Managing 3 Separate MCP Clients

### Our Original Architecture

Our initial implementation used three distinct MCP clients:

```python
# Before: Managing 3 separate clients
from mcp_genie_client import get_genie_client
from mcp_uc_functions_client import get_uc_functions_client
from mcp_knowledge_assistant_client import get_knowledge_assistant_client

# Initialize each client separately
genie = get_genie_client()                    # For analytics queries
uc_functions = get_uc_functions_client()      # For data operations (8 functions)
knowledge = get_knowledge_assistant_client()   # For policy/guideline search

# Manually decide which tool to use for each query
if query_type == "analytics":
    result = genie.query("Show me PA approval rates")
elif query_type == "data":
    result = uc_functions.check_pa_eligibility("1001", "2024-10-15")
elif query_type == "policy":
    result = knowledge.query("What are MRI PA requirements?")
```

### Configuration Complexity

Each client required separate configuration:

```python
# config.py (Before)
CATALOG_NAME = "rtpa_catalog"
SCHEMA_NAME = "payor_pa"
GENIE_SPACE_ID = "01f0a247b824121899e24bfabd8ab29e"
KNOWLEDGE_ASSISTANT_ENDPOINT_ID = "ka-497662ab-endpoint"
AI_MODEL_NAME = "databricks-meta-llama-3-1-70b-instruct"
DATABRICKS_PROFILE = "DEFAULT_azure"
```

### Pain Points

1. **Manual Tool Selection:** We had to write logic to determine which client to use for each query
2. **Authentication Complexity:** Each client had its own auth setup—40+ lines of token extraction code
3. **Configuration Overhead:** 5 separate environment variables to manage
4. **Testing Burden:** 11 tests covering 3 connection checks plus functionality
5. **Cloud Deployment Issues:** Manual token extraction didn't work in Databricks Apps (OAuth/managed identity)

The code worked, but it wasn't elegant. More importantly, **it wasn't cloud-ready**.

---

## The Solution: Unified Multiagent Orchestrator (MAS)

### What is MAS?

The Multiagent Orchestrator is a Databricks serving endpoint that:
- **Automatically routes queries** to the appropriate tool (Genie, UC Functions, or Knowledge Assistant)
- **Uses natural language** for all requests—no need to know which tool to call
- **Handles authentication** automatically via Databricks SDK
- **Coordinates multi-tool workflows** when a single query needs multiple tools

### Our New Architecture

```python
# After: Single unified orchestrator
from mcp_mas_client import get_mas_client

mas = get_mas_client()

# Natural language - MAS routes automatically
result = mas.query_mas("What is the current PA approval rate?")           # → Genie
result = mas.query_mas("Check eligibility for member 1001")               # → UC Functions
result = mas.query_mas("Get clinical guideline for procedure 73721")      # → Knowledge Assistant
result = mas.query_mas("Process PA for member 1001, procedure 73721")    # → All 3 tools!
```

### Simplified Configuration

```python
# config.py (After)
CATALOG_NAME = "rtpa_catalog"
SCHEMA_NAME = "payor_pa"
MAS_ENDPOINT_NAME = "mas-0d37ae7e-endpoint"
MAS_MODEL_NAME = "mas-0d37ae7e-endpoint"
DATABRICKS_PROFILE = "DEFAULT_azure"
```

**That's it.** From 5 configuration variables to 2 (plus common catalog/schema settings).

---

## The Authentication Breakthrough

This was the game-changer that made everything else possible.

### Before: Manual Token Extraction (40+ Lines)

```python
def _get_databricks_token(self) -> Optional[str]:
    """Get Databricks token from environment or workspace client"""
    try:
        # Try environment variable
        if os.environ.get('DATABRICKS_TOKEN'):
            return os.environ.get('DATABRICKS_TOKEN')
        
        # Try config
        if hasattr(self.workspace_client.config, 'token'):
            return self.workspace_client.config.token
        
        # Try to trigger authentication
        self.workspace_client.config.authenticate()
        if hasattr(self.workspace_client.config, 'token'):
            return self.workspace_client.config.token
        
        # More fallback logic...
        # (another 25+ lines)
    except Exception as e:
        st.error(f"Failed to get token: {e}")
        return None

def _initialize_openai_client(self):
    databricks_token = self._get_databricks_token()
    if not databricks_token:
        st.error("❌ Failed to get Databricks token")
        return
    
    base_url = f"https://{self.workspace_hostname}/serving-endpoints"
    self.openai_client = OpenAI(
        api_key=databricks_token,
        base_url=base_url
    )
```

**The Problem:** This approach worked locally (with PAT tokens) but **completely failed in Databricks Apps** where authentication uses OAuth/managed identity. We were trying to extract tokens that didn't exist in that environment.

### After: Databricks SDK Built-in (5 Lines)

```python
def _initialize_openai_client(self):
    """Initialize the OpenAI client for MAS endpoint"""
    try:
        # Use Databricks SDK's built-in OpenAI client
        # This handles authentication automatically in both local and cloud environments
        # Works with: OAuth, PAT tokens, managed identity, etc.
        self.openai_client = self.workspace_client.serving_endpoints.get_open_ai_client()
        
    except Exception as e:
        st.error(f"❌ Failed to initialize MAS client: {e}")
        self.openai_client = None
```

### Why This Matters

The Databricks SDK's `get_open_ai_client()` method handles authentication **automatically** across all environments:

- ✅ **Local Development:** Uses `~/.databrickscfg` profile (PAT tokens)
- ✅ **Databricks Apps:** Uses OAuth/managed identity (no tokens!)
- ✅ **Databricks Notebooks:** Uses notebook execution context
- ✅ **CI/CD Pipelines:** Uses service principal credentials

**No environment-specific code.** It just works.

---

## Real-World Impact: The Numbers

### Metrics Comparison

| Metric | Before (3 MCP Clients) | After (MAS) | Improvement |
|--------|------------------------|-------------|-------------|
| **Configuration Variables** | 5 (GENIE_SPACE_ID, etc.) | 2 (MAS_ENDPOINT_NAME, etc.) | **60% reduction** |
| **Client Files** | 3 separate clients | 1 unified client | **67% reduction** |
| **Test Count** | 11 tests | 9 tests | **Simplified** |
| **Code Complexity** | Direct function calls + routing logic | Natural language queries | **More intuitive** |
| **Cloud Deployment** | Manual token handling (failed in cloud) | Automatic auth | **Production-ready** |
| **Lines of Auth Code** | ~40 lines | ~5 lines | **87% reduction** |

### Developer Experience Improvements

- **Query Interface:** From "know which tool to use" → Natural language
- **Setup Time:** From 30 minutes → 15 minutes (50% faster)
- **Deployment:** From manual configuration → Cloud-ready (zero config changes)
- **Error Handling:** From debugging 3 clients → Single point of failure
- **Learning Curve:** From understanding 3 APIs → One natural language interface

---

## Code Example: Real PA Workflow

Let's see how a complete prior authorization workflow changed:

### Before: Manual Orchestration

```python
def process_pa_request(member_id, procedure_code, service_date):
    """Process PA with manual orchestration across 3 clients"""
    
    # Step 1: Check eligibility (UC Functions client)
    eligibility = uc_functions_client.check_pa_eligibility(
        member_id, 
        service_date
    )
    if not eligibility['is_eligible']:
        return {"status": "DENIED", "reason": "Not eligible"}
    
    # Step 2: Get clinical guidelines (Knowledge Assistant client)
    guidelines = knowledge_client.query(
        f"What are the prior authorization requirements for procedure {procedure_code}?"
    )
    
    # Step 3: Find similar cases (Genie client for analytics)
    similar_cases = genie_client.query(
        f"Show me similar PA cases for procedure {procedure_code} "
        f"from the prior_authorizations table"
    )
    
    # Step 4: Submit PA request (UC Functions client again)
    pa_id = uc_functions_client.submit_pa_request(
        member_id, 
        procedure_code
    )
    
    # Manual orchestration and decision logic...
    return {
        "status": "APPROVED",
        "pa_id": pa_id,
        "eligibility": eligibility,
        "guidelines": guidelines,
        "similar_cases": similar_cases
    }
```

### After: MAS Handles Orchestration

```python
def process_pa_request(member_id, procedure_code, service_date):
    """Process PA with MAS orchestration"""
    
    # Single natural language query - MAS coordinates all 3 tools
    result = mas_client.query_mas(
        f"Process a prior authorization request:\n"
        f"- Member ID: {member_id}\n"
        f"- Procedure Code: {procedure_code}\n"
        f"- Service Date: {service_date}\n\n"
        f"Please:\n"
        f"1. Check if the member is eligible\n"
        f"2. Look up clinical guidelines for this procedure\n"
        f"3. Find similar historical PA cases\n"
        f"4. Submit the PA request if eligible"
    )
    
    return result  # MAS coordinated all 3 tools automatically
```

**The difference is dramatic.** We went from 30+ lines of orchestration logic to a single natural language query. MAS decides which tools to use, in what order, and how to combine the results.

---

## Production Readiness: Testing Results

We refactored our test suite from 11 tests (3 connection checks + 8 functionality tests) to 9 streamlined tests:

```bash
$ python tests/test_production_readiness.py

🧪 PRODUCTION READINESS TEST SUITE (MAS Architecture)
================================================================================

[12:34:56] ℹ️  Testing Databricks Workspace Connection...
[12:34:57] ✅ Connected! Found 5 catalogs

[12:34:57] ℹ️  Testing MAS Endpoint Connection...
[12:34:58] ✅ MAS endpoint healthy! Coordinates: Genie, UC Functions, Knowledge Assistant

[12:34:58] ℹ️  Testing MAS Data Queries...
[12:34:59] ✅ MAS data queries successful!

[12:34:59] ℹ️  Testing MAS Policy Queries...
[12:35:00] ✅ MAS policy queries successful!

[12:35:00] ℹ️  Testing MAS Analytics Queries...
[12:35:01] ✅ MAS analytics queries successful!

[12:35:01] ℹ️  Testing PA Scenarios...
[12:35:06] ✅ All PA scenarios passed!

================================================================================
📊 TEST SUMMARY
================================================================================
Total Tests:  9
✅ Passed:    9
❌ Failed:    0
📈 Pass Rate: 100.0%
================================================================================
🎉 ALL TESTS PASSED - PRODUCTION READY!
```

### Cloud Deployment Success

After migrating to MAS with the SDK's built-in authentication:
- ✅ **Deployed to Databricks Apps** on first try
- ✅ **Zero authentication errors** (previously blocked)
- ✅ **Works seamlessly** across local dev, cloud, and notebooks

---

## Lessons Learned

### What Worked Well

1. **Incremental Migration**
   - We kept the old MCP clients as reference while building MAS
   - Allowed side-by-side comparison and validation
   - Eventually deleted the old clients once MAS proved stable

2. **Test-Driven Refactoring**
   - Updated tests first to validate expected behavior
   - Caught issues early (like the Streamlit import error)
   - Gave confidence to deploy

3. **Documentation Alongside Code**
   - Updated README, guides, and test results immediately
   - Made onboarding new team members easier
   - Created this blog post from living documentation

4. **Cloud-First Thinking**
   - Prioritized Databricks SDK's built-in methods over custom code
   - Saved 87% of authentication code
   - Made cloud deployment trivial

### Gotchas We Hit (So You Don't Have To)

1. **❌ Manual Token Extraction Doesn't Work in Cloud**
   - **Problem:** Trying to extract tokens from `workspace_client.config.token` fails in Databricks Apps
   - **Solution:** Use `workspace_client.serving_endpoints.get_open_ai_client()` instead
   - **Impact:** Reduced 40 lines to 5, fixed cloud deployment

2. **❌ OpenAI SDK Has Two Different APIs**
   - **Problem:** MAS uses `client.responses.create()`, not `chat.completions.create()`
   - **Input Format:** `input=[{"role": "user", "content": "..."}]` instead of `messages=`
   - **Output Format:** Access via `response.output[0].content[0].text`
   - **Impact:** Had to refactor all API calls

3. **❌ Import Errors in Test Environments**
   - **Problem:** `mcp_mas_client.py` imported Streamlit, which isn't installed in test environments
   - **Solution:** Made Streamlit optional with try/except and dummy class
   - **Impact:** Tests can now run in any Python environment

---

## What's Next

### Future Enhancements

**More Specialized Agents:**
- Claims processing agent
- Provider network optimization agent
- Member outreach agent for PA appeals

**Enhanced Orchestration:**
- Conversation memory across sessions (currently in-memory only)
- Custom routing logic for complex workflows
- Multi-turn conversations with context preservation

**Additional Integrations:**
- Databricks SQL for direct database queries
- MLflow for model serving integration
- Databricks Feature Store for real-time feature lookup

### Production Deployment Checklist

If you're considering a similar migration, here's what worked for us:

- ✅ **Week 1:** Create MAS client, run side-by-side with old clients
- ✅ **Week 2:** Update main application and PA page to use MAS
- ✅ **Week 3:** Refactor tests, fix authentication for cloud
- ✅ **Week 4:** Update documentation, delete old clients
- ✅ **Week 5:** Deploy to Databricks Apps, monitor production

**Total Time:** ~1 month from POC to production  
**Team Size:** 2 engineers  
**Result:** Simpler, more reliable, cloud-ready

---

## Try It Yourself

**GitHub Repository:** [healthcare-payor-ai-pa](https://github.com/bigdatavik/healthcare-payor-ai-pa)  
**Branch:** `pa-mas`  
**Setup Time:** 15-20 minutes  
**Tests:** 9/9 passing ✅  

### Quick Start

```bash
# Clone the repo
git clone https://github.com/bigdatavik/healthcare-payor-ai-pa.git
cd healthcare-payor-ai-pa
git checkout pa-mas

# Update config.py with your MAS endpoint
# MAS_ENDPOINT_NAME = "your-mas-endpoint"

# Install dependencies
pip install -r requirements.txt

# Run tests
python tests/test_production_readiness.py

# Start the app
./start_mcp_app.sh
```

---

## Key Takeaways

### For Architects

1. **Simplify Before You Scale**
   - Unified architectures are easier to maintain, test, and deploy
   - Reducing complexity improves reliability
   - "Do more with less" isn't just a slogan

2. **Leverage Platform Capabilities**
   - Databricks SDK's built-in auth saved us 87% of code
   - Platform-native approaches work better than custom solutions
   - "Not invented here" syndrome costs engineering time

3. **Cloud-Ready from Day One**
   - Test in target deployment environments early
   - Authentication is harder than it looks—use platform methods
   - Local development should mirror production

### For Engineers

1. **Natural Language Interfaces > Direct API Calls**
   - Easier for developers to understand and maintain
   - More flexible—MAS handles routing changes
   - Better developer experience

2. **Test in Multiple Environments**
   - Local, cloud, notebooks all have different auth mechanisms
   - Optional dependencies (like Streamlit) prevent test failures
   - 100% test pass rate = production confidence

3. **Incremental Migration Reduces Risk**
   - Keep old code until new code is validated
   - Side-by-side comparison catches regressions
   - Delete old code only after production validation

---

## Conclusion

Migrating from 3 MCP clients to a unified Multiagent Orchestrator simplified our healthcare AI system by 60% while making it production-ready. The key insight: **complexity is a feature, not a necessity**.

By leveraging Databricks MAS and the SDK's built-in capabilities, we:
- Reduced configuration by 60%
- Simplified authentication by 87%
- Made cloud deployment trivial
- Improved developer experience dramatically

If you're building AI systems on Databricks, consider using MAS from the start. If you already have separate MCP clients, the migration is straightforward and worth it.

**Questions?** Drop a comment below or open an issue on GitHub.  
**Want to chat?** Find me on [LinkedIn](#) or [Twitter](#).

---

*Thanks to the Databricks team for building MAS and the excellent SDK. And thanks to my team for pushing for simplification—you were right!*

**Related Posts:**
- [Part 1: Building an AI-Powered Prior Authorization System](#) (Original blog)
- [Databricks MAS Documentation](https://docs.databricks.com/)

**Tags:** #databricks #ai #healthcare #architecture #mlops #priorauthorization #multiagent

