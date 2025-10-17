# Testing Guide

## Production Readiness Test Suite

This automated test suite verifies all critical components before deployment using the Multiagent Orchestrator (MAS).

### What It Tests

#### Connection Tests (1-2)

1. **✅ Databricks Workspace Connection**
   - Verifies credentials and connectivity
   - Lists catalogs to confirm access

2. **✅ MAS Endpoint Connection**
   - MAS endpoint health check
   - Verifies unified orchestrator is accessible
   - Tests integration with Genie, UC Functions, and Knowledge Assistant

#### MAS Query Tests (3-5)

3. **✅ MAS Data Queries (UC Functions)**
   - Natural language queries for data operations
   - Tests member eligibility, guideline lookup, PA submission
   - Validates UC Functions integration via MAS

4. **✅ MAS Policy Queries (Knowledge Assistant)**
   - Natural language queries for policy search
   - Example: "What are the requirements for MRI prior authorization?"
   - Tests Knowledge Assistant integration via MAS

5. **✅ MAS Analytics Queries (Genie)**
   - Natural language queries for analytics
   - Example: "What is the total number of prior authorizations?"
   - Tests Genie integration via MAS

#### PA Scenario Tests (6-9)

6. **✅ PA Eligibility Check Scenario**
   - Tests member eligibility lookup via MAS
   - Verifies date-based queries

7. **✅ Clinical Guideline Lookup**
   - Tests procedure code lookup via MAS
   - Validates guideline data retrieval

8. **✅ Similar Cases Search**
   - Tests historical PA case lookup via MAS
   - Verifies result filtering

9. **✅ Complete PA Request Flow**
   - Tests end-to-end PA submission via MAS
   - Verifies approval workflow

---

## Running Tests

### Quick Test (Recommended)
```bash
python tests/test_production_readiness.py
```

### Expected Output
```
🧪 PRODUCTION READINESS TEST SUITE (MAS Architecture)
================================================================================

[12:34:56] ℹ️ Testing Databricks Workspace Connection...
[12:34:57] ✅ Connected! Found 5 catalogs
[12:34:57] ℹ️ Testing MAS Endpoint Connection...
[12:34:58] ✅ MAS endpoint healthy! Coordinates: Genie, UC Functions, Knowledge Assistant
[12:34:58] ℹ️ Testing MAS Data Queries...
[12:34:59] ✅ MAS data queries successful!
[12:34:59] ℹ️ Testing MAS Policy Queries...
[12:35:00] ✅ MAS policy queries successful!
[12:35:00] ℹ️ Testing MAS Analytics Queries...
[12:35:01] ✅ MAS analytics queries successful!
[12:35:01] ℹ️ Testing PA Scenarios...
...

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

**❌ MAS Endpoint Connection Failed**
- Verify `MAS_ENDPOINT_NAME` in `config.py`
- Check endpoint is deployed and running in Databricks workspace
- Confirm serving endpoint status in Databricks UI
- Test manually: `python -c "from mcp_mas_client import get_mas_client; print(get_mas_client().get_health_status())"`

**❌ MAS Authentication Failed**
- The MAS client uses Databricks SDK's built-in authentication
- Works automatically in local (PAT), cloud (OAuth), and notebook environments
- No manual token configuration needed
- If still failing, check workspace client initialization

**❌ UC Functions Failed (via MAS)**
- Verify `CATALOG_NAME` and `SCHEMA_NAME` in `config.py`
- Check catalog/schema exists: `databricks catalogs list`
- Run setup notebook: `notebooks/define_rtpa_uc_tables_and_functions.ipynb`
- Test direct SQL access to functions

**❌ PA Scenarios Failed**
- Ensure MAS endpoint is healthy first
- Check table data exists in `rtpa_catalog.payor_pa.*`
- Review function definitions in notebook
- Try simpler MAS queries to isolate the issue

---

## MAS Authentication

The MAS client uses Databricks SDK's built-in authentication, which automatically works across all environments:

### Local Development
- Uses `~/.databrickscfg` profile (PAT token)
- Specify profile in `config.py` via `DATABRICKS_PROFILE`
- No additional configuration needed

### Databricks Cloud (Apps)
- Uses OAuth/managed identity automatically
- No token extraction or manual configuration
- Seamlessly integrates with Databricks Apps runtime

### Databricks Notebooks
- Uses notebook execution context
- Authentication handled by runtime
- Works out-of-the-box

**Key Benefit:** Single authentication method that works everywhere, no environment-specific code!

---

## Manual Testing

For interactive testing, use the Streamlit app:

```bash
./start_mcp_app.sh
```

Then test scenarios from `docs/PA_DEMO_EXAMPLES.md`

---

## CI/CD Integration

Add to your deployment pipeline:

```yaml
test:
  script:
    - python tests/test_production_readiness.py
  rules:
    - if: $CI_COMMIT_BRANCH == "main"
```

---

## Additional Test Scripts

Current test scripts:
- `tests/test_production_readiness.py` - Complete integration test suite (9 tests)
- `test_pa_tools.py` - PA-specific tool validation

---

## Support

If tests fail and you need help:
1. Review the specific error messages
2. Check `config.py` settings (especially `MAS_ENDPOINT_NAME`)
3. Verify Databricks workspace setup
4. Review `docs/QUICK_START_COMMANDS.md` for setup steps
5. Check MAS endpoint status in Databricks workspace

