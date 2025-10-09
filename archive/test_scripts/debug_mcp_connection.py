#!/usr/bin/env python3
"""Debug MCP connection in real-time"""
import sys
from databricks_mcp import DatabricksMCPClient
from databricks.sdk import WorkspaceClient
from config import CATALOG_NAME, SCHEMA_NAME, DATABRICKS_PROFILE, WORKSPACE_HOSTNAME

print("=" * 80)
print("DEBUG: MCP Connection Test")
print("=" * 80)

print(f"\n1. Configuration:")
print(f"   Catalog: {CATALOG_NAME}")
print(f"   Schema: {SCHEMA_NAME}")
print(f"   Profile: {DATABRICKS_PROFILE}")
print(f"   Hostname: {WORKSPACE_HOSTNAME}")

mcp_url = f"https://{WORKSPACE_HOSTNAME}/api/2.0/mcp/functions/{CATALOG_NAME}/{SCHEMA_NAME}"
print(f"\n2. MCP URL: {mcp_url}")

print(f"\n3. Creating workspace client...")
workspace_client = WorkspaceClient(profile=DATABRICKS_PROFILE)
print(f"   ✅ Workspace client created")

print(f"\n4. Creating MCP client...")
try:
    mcp_client = DatabricksMCPClient(
        server_url=mcp_url,
        workspace_client=workspace_client
    )
    print(f"   ✅ MCP client created")
except Exception as e:
    print(f"   ❌ Failed to create MCP client: {e}")
    sys.exit(1)

print(f"\n5. Listing tools...")
try:
    tools = list(mcp_client.list_tools())
    print(f"   ✅ Found {len(tools)} tools")
    for tool in tools:
        print(f"      - {tool.name}")
except Exception as e:
    print(f"   ❌ Failed to list tools: {e}")
    import traceback
    traceback.print_exc()
    sys.exit(1)

print(f"\n6. Testing call_tool...")
try:
    result = mcp_client.call_tool(
        f"{CATALOG_NAME}__{SCHEMA_NAME}__check_pa_eligibility",
        {"input_member_id": "1001", "input_service_date": "2024-10-15"}
    )
    print(f"   ✅ call_tool succeeded!")
    print(f"   Result: {result}")
except Exception as e:
    print(f"   ❌ call_tool failed: {e}")
    print(f"\n   Full error details:")
    import traceback
    traceback.print_exc()
    
    # Try to extract the real error
    error_str = str(e)
    if "ExceptionGroup" in error_str:
        print(f"\n   This is an ExceptionGroup - looking for nested error...")
        if hasattr(e, 'exceptions'):
            for exc in e.exceptions:
                print(f"   Nested exception: {exc}")

print("\n" + "=" * 80)
print("Test complete")
print("=" * 80)



