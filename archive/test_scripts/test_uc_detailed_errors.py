#!/usr/bin/env python3
"""Test UC Functions with detailed error reporting"""
import sys
import os
os.environ['_STREAMLIT_RUNTIME_PROD'] = ''

from databricks_mcp import DatabricksMCPClient
from databricks.sdk import WorkspaceClient
import traceback

CATALOG = "rtpa_catalog"
SCHEMA = "payor_pa"

workspace_client = WorkspaceClient(profile="DEFAULT_azure")
mcp_url = f"https://adb-984752964297111.11.azuredatabricks.net/api/2.0/mcp/functions/{CATALOG}/{SCHEMA}"

mcp_client = DatabricksMCPClient(
    server_url=mcp_url,
    workspace_client=workspace_client
)

print("=" * 80, file=sys.stderr)
print("Testing UC Functions with Detailed Errors", file=sys.stderr)
print("=" * 80, file=sys.stderr)

# Test the failing functions one by one
tests = [
    ("check_pa_eligibility", {"member_id": "1001", "service_date": "2024-10-15"}),
    ("get_clinical_guideline", {"procedure_code": "73721"}),
]

for func_name, args in tests:
    full_name = f"{CATALOG}__{SCHEMA}__{func_name}"
    print(f"\n{'='*80}", file=sys.stderr)
    print(f"Testing: {func_name}", file=sys.stderr)
    print(f"{'='*80}", file=sys.stderr)
    
    try:
        result = mcp_client.call_tool(full_name, args)
        
        if result.isError:
            print(f"❌ Function returned error", file=sys.stderr)
            print(f"Content: {result.content}", file=sys.stderr)
        else:
            print(f"✅ SUCCESS", file=sys.stderr)
            print(f"Result: {result.content}", file=sys.stderr)
            
    except Exception as e:
        print(f"❌ EXCEPTION: {type(e).__name__}: {e}", file=sys.stderr)
        print(f"\nFull traceback:", file=sys.stderr)
        traceback.print_exc(file=sys.stderr)
        
        # Try to extract more details
        if hasattr(e, '__cause__'):
            print(f"\nCaused by: {e.__cause__}", file=sys.stderr)
        if hasattr(e, 'args'):
            print(f"\nArgs: {e.args}", file=sys.stderr)



