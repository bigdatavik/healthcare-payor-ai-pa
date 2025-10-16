# Integrate Multiagent Orchestrator (MAS) Endpoint

## Overview

Replace individual MCP clients with a unified multiagent orchestrator endpoint that coordinates Genie, UC Functions, and Knowledge Assistant automatically.

## Changes Required

### 1. Update Configuration (`config.py`)

Add new MAS configuration section:

- `MAS_ENDPOINT_NAME`: The serving endpoint name (e.g., "mas-0d37ae7e-endpoint")
- `MAS_MODEL_NAME`: Model identifier for the MAS endpoint
- Add these to environment variable overrides
- Update `validate_config()` to include MAS configuration

### 2. Create MAS Client Wrapper (`mcp_mas_client.py`)

New file to handle MAS communication:

- Use OpenAI SDK with `client.responses.create()` API
- Initialize with DATABRICKS_TOKEN and workspace base_url
- Provide `query_mas()` method for sending natural language queries
- Return formatted responses from the orchestrator
- Include health check and error handling

### 3. Update Main Application (`enhanced_healthcare_payor_app_mcp.py`)

Replace MCP client initialization and usage:

- Import MAS client instead of individual MCP clients
- Replace `EnhancedHealthcarePayorAgentMCP` class to use MAS client
- Simplify `_setup_clients()` to initialize only MAS client
- Remove `_setup_tools()` and `_setup_agent()` (MAS handles orchestration)
- Update `chat()` method to call MAS directly via `query_mas()`
- Keep `AI_MODEL_NAME` config for any fallback/generic operations
- Update MCP status dashboard to show MAS connection status

### 4. Update Prior Authorization Page (`pages/02_🏥_Prior_Authorization.py`)

Replace MCP client usage with MAS:

- Update `RTPAAgent` class to use MAS client
- Simplify initialization - remove individual client setup
- Update all tool calls to use MAS query instead:
  - `check_pa_eligibility()` → MAS query
  - `get_clinical_guideline()` → MAS query
  - `get_similar_pa_cases()` → MAS query
  - Knowledge Assistant queries → MAS query
  - Genie analytics → MAS query
- Update Quick Lookup to use MAS
- Keep structured result parsing for UI display

### 5. Keep Legacy for Reference

Optionally keep existing MCP client files for reference:

- Add comments indicating they're deprecated
- Keep `mcp_genie_client.py`, `mcp_uc_functions_client.py`, `mcp_knowledge_assistant_client.py` for reference only

## Key Implementation Notes

1. **API Difference**: MAS uses `responses.create()` not `chat.completions.create()`
2. **Input Format**: `input=[{"role": "user", "content": "..."}]` instead of `messages=`
3. **Output Format**: Access via `response.output[0].content[0].text`
4. **Automatic Tool Selection**: MAS orchestrator decides which tools to use
5. **Backward Compatibility**: Maintain same UI/UX, just different backend

## Implementation Status

### ✅ Completed

- [x] Add MAS endpoint configuration to config.py with validation
- [x] Create mcp_mas_client.py with OpenAI responses API integration
- [x] Update enhanced_healthcare_payor_app_mcp.py to use MAS client
- [x] Update pages/02_🏥_Prior_Authorization.py to use MAS client
- [x] Mark legacy MCP client files as deprecated

### 🔄 Testing Required

- [ ] Test main page chat functionality
- [ ] Test PA submission with all 5 data sources
- [ ] Test analytics dashboard
- [ ] Test quick lookup
- [ ] Test AI search

## Architecture Benefits

- **Simplified**: Single endpoint instead of managing 3 separate MCP clients
- **Automatic Tool Selection**: MAS orchestrator decides which tool to use
- **Natural Language**: All queries are now in plain English
- **Unified**: Single conversation history across all tools
- **Maintainable**: Less code, cleaner architecture

## Files Modified

1. `config.py` - Added MAS configuration
2. `mcp_mas_client.py` - New MAS client implementation
3. `enhanced_healthcare_payor_app_mcp.py` - Updated to use MAS
4. `pages/02_🏥_Prior_Authorization.py` - Updated to use MAS
5. `mcp_genie_client.py` - Marked as deprecated
6. `mcp_uc_functions_client.py` - Marked as deprecated
7. `mcp_knowledge_assistant_client.py` - Marked as deprecated

## Configuration

Update `config.py` with your MAS endpoint details:

```python
MAS_ENDPOINT_NAME = "mas-0d37ae7e-endpoint"  # Your MAS endpoint name
MAS_MODEL_NAME = "mas-0d37ae7e-endpoint"     # Model identifier
```

## Git Branch

Implementation completed on branch: `pa-mas`

To test:
```bash
git checkout pa-mas
streamlit run enhanced_healthcare_payor_app_mcp.py
```

