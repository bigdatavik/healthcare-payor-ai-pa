#!/usr/bin/env python3
"""
Quick test script to verify UC Functions are accessible
"""

from databricks.sdk import WorkspaceClient
from config import CATALOG_NAME, SCHEMA_NAME, DATABRICKS_PROFILE

print("🧪 Testing UC Functions Direct Access")
print("=" * 60)

# Initialize workspace client
try:
    if DATABRICKS_PROFILE == "auto-detect":
        workspace_client = WorkspaceClient()
    else:
        workspace_client = WorkspaceClient(profile=DATABRICKS_PROFILE)
    print(f"✅ Workspace client initialized with profile: {DATABRICKS_PROFILE}")
except Exception as e:
    print(f"❌ Failed to initialize workspace client: {e}")
    exit(1)

# Test 1: List functions in schema
print(f"\n📋 Test 1: Listing functions in {CATALOG_NAME}.{SCHEMA_NAME}")
try:
    functions = workspace_client.functions.list(
        catalog_name=CATALOG_NAME,
        schema_name=SCHEMA_NAME
    )
    function_list = list(functions)
    print(f"✅ Found {len(function_list)} functions:")
    for func in function_list:
        print(f"   - {func.name}")
except Exception as e:
    print(f"❌ Failed to list functions: {e}")

# Test 2: Try to call check_pa_eligibility
print(f"\n🔧 Test 2: Calling check_pa_eligibility function")
function_name = f"{CATALOG_NAME}.{SCHEMA_NAME}.check_pa_eligibility"
try:
    # Try using execute_statement (SQL approach)
    from databricks.sdk.service import sql
    
    result = workspace_client.statement_execution.execute_statement(
        warehouse_id="your_warehouse_id",  # You'll need to provide this
        statement=f"SELECT * FROM {function_name}('1001', '2024-10-15')",
        wait_timeout="30s"
    )
    print(f"✅ Function call successful!")
    print(f"Result: {result}")
except Exception as e:
    print(f"⚠️ SQL approach failed: {e}")
    
    # Try direct function call API
    try:
        print(f"\n🔄 Trying direct function call API...")
        result = workspace_client.functions.get(
            name=function_name
        )
        print(f"✅ Function found: {result.full_name}")
        print(f"   Input params: {result.input_params}")
        print(f"   Return type: {result.return_params}")
    except Exception as e2:
        print(f"❌ Direct API also failed: {e2}")

print("\n" + "=" * 60)
print("Test complete!")


