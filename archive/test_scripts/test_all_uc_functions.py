#!/usr/bin/env python3
"""Test all UC Functions via MCP"""
import sys
import os
os.environ['_STREAMLIT_RUNTIME_PROD'] = ''

from databricks_mcp import DatabricksMCPClient
from databricks.sdk import WorkspaceClient
import json

CATALOG = "rtpa_catalog"
SCHEMA = "payor_pa"

workspace_client = WorkspaceClient(profile="DEFAULT_azure")
mcp_url = f"https://adb-984752964297111.11.azuredatabricks.net/api/2.0/mcp/functions/{CATALOG}/{SCHEMA}"

mcp_client = DatabricksMCPClient(
    server_url=mcp_url,
    workspace_client=workspace_client
)

tests = [
    {
        "name": "check_pa_eligibility",
        "args": {"input_member_id": "1001", "input_service_date": "2024-10-15"}
    },
    {
        "name": "get_clinical_guideline", 
        "args": {"input_procedure_code": "73721"}
    },
    {
        "name": "get_similar_pa_cases",
        "args": {"input_procedure_code": "73721", "limit_count": 5}
    },
    {
        "name": "get_pa_analytics",
        "args": {"start_date": "2024-09-01", "end_date": "2024-10-15"}
    },
    {
        "name": "submit_pa_request",
        "args": {"input_member_id": "1001", "input_procedure_code": "73721"}
    }
]

print("=" * 80, file=sys.stderr)
print("Testing All UC Functions via MCP", file=sys.stderr)
print("=" * 80, file=sys.stderr)

passed = 0
failed = 0

for test in tests:
    func_name = f"{CATALOG}__{SCHEMA}__{test['name']}"
    print(f"\n📋 Testing: {test['name']}", file=sys.stderr)
    print(f"   Function: {func_name}", file=sys.stderr)
    print(f"   Args: {test['args']}", file=sys.stderr)
    
    try:
        result = mcp_client.call_tool(func_name, test['args'])
        
        if result.isError:
            print(f"   ❌ FAILED (isError=True)", file=sys.stderr)
            print(f"   Error: {result.content}", file=sys.stderr)
            failed += 1
        else:
            print(f"   ✅ SUCCESS", file=sys.stderr)
            # Parse and display result nicely
            if result.content and len(result.content) > 0:
                text_content = result.content[0].text
                try:
                    data = json.loads(text_content)
                    if isinstance(data, dict) and 'rows' in data:
                        print(f"   Rows returned: {len(data['rows'])}", file=sys.stderr)
                        if len(data['rows']) > 0:
                            print(f"   Sample: {data['rows'][0]}", file=sys.stderr)
                    else:
                        print(f"   Result: {text_content[:200]}", file=sys.stderr)
                except:
                    print(f"   Result: {text_content[:200]}", file=sys.stderr)
            passed += 1
            
    except Exception as e:
        print(f"   ❌ EXCEPTION: {e}", file=sys.stderr)
        failed += 1

print("\n" + "=" * 80, file=sys.stderr)
print(f"SUMMARY: {passed} passed, {failed} failed out of {len(tests)} tests", file=sys.stderr)
print("=" * 80, file=sys.stderr)




