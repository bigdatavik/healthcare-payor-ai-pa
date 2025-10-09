# Testing Guide

## Production Readiness Test Suite

This automated test suite verifies all critical components before deployment.

### What It Tests

#### Connection Tests (1-4)

1. **✅ Databricks Workspace Connection**
   - Verifies credentials and connectivity
   - Lists catalogs to confirm access

2. **✅ Genie MCP Server Connection**
   - Connection health
   - Tool availability

3. **✅ UC Functions MCP Server Connection**
   - Connection health
   - Function availability (8 functions)

4. **✅ Knowledge Assistant Connection**
   - Endpoint connectivity
   - Authentication

#### Real Query Tests (5-6)

5. **✅ Genie Analytics Query**
   - Example: "What is the total number of prior authorizations?"
   - Tests natural language to SQL conversion
   - Validates data retrieval

6. **✅ Knowledge Assistant Document Search**
   - Example: "What are the requirements for MRI prior authorization?"
   - Tests document retrieval
   - Validates policy search

#### UC Function Tests (7-11)

7. **✅ PA Eligibility Check**
   - Function: `check_pa_eligibility`
   - Tests member eligibility lookup
   - Verifies date-based queries

8. **✅ Clinical Guideline Retrieval**
   - Function: `get_clinical_guideline`
   - Tests procedure code lookup
   - Validates guideline data

9. **✅ Similar Cases Search**
   - Function: `get_similar_pa_cases`
   - Tests historical PA case lookup
   - Verifies result filtering

10. **✅ PA Analytics**
    - Function: `get_pa_analytics`
    - Tests date-range queries
    - Validates metric calculations

11. **✅ PA Submission**
    - Function: `submit_pa_request`
    - Tests end-to-end PA submission
    - Verifies approval workflow

---

## Running Tests

### Quick Test (Recommended)
```bash
python test_production_readiness.py
```

### Expected Output
```
🧪 PRODUCTION READINESS TEST SUITE
================================================================================

[12:34:56] ℹ️ Testing Databricks Workspace Connection...
[12:34:57] ✅ Connected! Found 5 catalogs
[12:34:57] ℹ️ Testing Genie MCP Connection...
[12:34:58] ✅ Genie MCP connected! Tools: 1
[12:34:58] ℹ️ Testing UC Functions MCP Connection...
[12:34:59] ✅ UC Functions MCP connected! Functions: 8
[12:34:59] ℹ️ Testing Knowledge Assistant Connection...
[12:35:00] ✅ Knowledge Assistant connected!
[12:35:00] ℹ️ Testing PA Scenarios...
...

================================================================================
📊 TEST SUMMARY
================================================================================
Total Tests:  11
✅ Passed:    11
❌ Failed:    0
📈 Pass Rate: 100.0%
================================================================================
🎉 ALL TESTS PASSED - PRODUCTION READY!
```

---

## Exit Codes

- **0** = All tests passed (production ready)
- **1** = Some failures (review before deployment)

---

## Interpreting Results

### 100% Pass Rate
✅ **PRODUCTION READY** - All systems operational

### 80-99% Pass Rate
⚠️ **REVIEW REQUIRED** - Check failed tests before deployment

### < 80% Pass Rate
🚨 **DO NOT DEPLOY** - Critical systems failing

---

## Troubleshooting

### Common Issues

**❌ Workspace Connection Failed**
- Check `config.py` for correct `DATABRICKS_PROFILE`
- Verify `.databrickscfg` has valid credentials
- Test with: `databricks auth profiles`

**❌ Genie MCP Connection Failed**
- Verify `GENIE_SPACE_ID` in `config.py`
- Check Genie space exists in workspace
- Confirm MCP server is enabled

**❌ UC Functions MCP Failed**
- Verify `CATALOG_NAME` and `SCHEMA_NAME` in `config.py`
- Check catalog/schema exists: `databricks catalogs list`
- Run setup notebook: `notebooks/define_rtpa_uc_tables_and_functions.ipynb`

**❌ Knowledge Assistant Failed**
- Verify `KNOWLEDGE_ASSISTANT_ENDPOINT_ID` in `config.py`
- Check endpoint is running in Databricks workspace
- Confirm serving endpoint status

**❌ PA Scenarios Failed**
- Ensure UC Functions are working first
- Check table data exists in `rtpa_catalog.payor_pa.*`
- Review function definitions in notebook

---

## Manual Testing

For interactive testing, use the Streamlit app:

```bash
./start_mcp_app.sh
```

Then test scenarios from `PA_DEMO_EXAMPLES.md`

---

## CI/CD Integration

Add to your deployment pipeline:

```yaml
test:
  script:
    - python test_production_readiness.py
  rules:
    - if: $CI_COMMIT_BRANCH == "main"
```

---

## Additional Test Scripts

Archived test scripts (development only):
- `archive/test_scripts/test_all_uc_functions.py` - UC Functions only
- `archive/test_scripts/test_mcp_direct.py` - Direct MCP testing
- `archive/test_scripts/debug_mcp_connection.py` - Connection debugging

---

## Support

If tests fail and you need help:
1. Review the specific error messages
2. Check `config.py` settings
3. Verify Databricks workspace setup
4. Review `RTPA_EXECUTION_GUIDE.md` for setup steps

