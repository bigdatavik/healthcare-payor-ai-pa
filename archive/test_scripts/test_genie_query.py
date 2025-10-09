#!/usr/bin/env python3
"""Quick test to find a working Genie query format"""
import os
os.environ['_STREAMLIT_RUNTIME_PROD'] = ''

from mcp_genie_client import GenieMCPClient
from config import WORKSPACE_HOSTNAME, GENIE_SPACE_ID, DATABRICKS_PROFILE, CATALOG_NAME, SCHEMA_NAME

print("Testing different Genie query formats...\n")

client = GenieMCPClient(
    workspace_hostname=WORKSPACE_HOSTNAME,
    genie_space_id=GENIE_SPACE_ID,
    profile=DATABRICKS_PROFILE
)

queries = [
    f"How many rows are in {CATALOG_NAME}.{SCHEMA_NAME}.prior_authorizations?",
    f"Show me prior authorizations from {CATALOG_NAME}.{SCHEMA_NAME}",
    "What tables are available?",
    f"Count records in {SCHEMA_NAME}.prior_authorizations",
]

for i, query in enumerate(queries, 1):
    print(f"{i}. Query: {query}")
    try:
        result = client.query_genie(query)
        if result.get("success"):
            print(f"   ✅ SUCCESS")
            print(f"   Result: {str(result.get('result', ''))[:100]}\n")
        else:
            print(f"   ❌ FAILED: {result.get('error', 'Unknown')[:80]}\n")
    except Exception as e:
        print(f"   ❌ EXCEPTION: {str(e)[:80]}\n")

