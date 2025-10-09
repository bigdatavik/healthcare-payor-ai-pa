#!/usr/bin/env python3
"""Direct MCP test without Streamlit interference"""
import sys
import os

# Ensure we're not in Streamlit context
os.environ['_STREAMLIT_RUNTIME_PROD'] = ''

from databricks_mcp import DatabricksMCPClient
from databricks.sdk import WorkspaceClient

CATALOG = "rtpa_catalog"
SCHEMA = "payor_pa"

print(f"Testing MCP for {CATALOG}.{SCHEMA}", file=sys.stderr, flush=True)

workspace_client = WorkspaceClient(profile="DEFAULT_azure")
mcp_url = f"https://adb-984752964297111.11.azuredatabricks.net/api/2.0/mcp/functions/{CATALOG}/{SCHEMA}"

print(f"MCP URL: {mcp_url}", file=sys.stderr, flush=True)

mcp_client = DatabricksMCPClient(
    server_url=mcp_url,
    workspace_client=workspace_client
)

print("Getting tools...", file=sys.stderr, flush=True)
tools = list(mcp_client.list_tools())
print(f"Found {len(tools)} tools", file=sys.stderr, flush=True)

for tool in tools:
    print(f"\nTool: {tool.name}", file=sys.stderr, flush=True)
    print(f"  Desc: {tool.description}", file=sys.stderr, flush=True)

# Test calling get_pa_analytics (which worked before)
print("\n\nTesting get_pa_analytics...", file=sys.stderr, flush=True)
try:
    result = mcp_client.call_tool(
        f"{CATALOG}__{SCHEMA}__get_pa_analytics",
        {"start_date": "2024-09-01", "end_date": "2024-10-15"}
    )
    print(f"SUCCESS: {result}", file=sys.stderr, flush=True)
except Exception as e:
    print(f"ERROR: {e}", file=sys.stderr, flush=True)
    import traceback
    traceback.print_exc()




