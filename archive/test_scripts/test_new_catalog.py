#!/usr/bin/env python3
"""
Test script to verify new catalog and schema setup
Run this after creating your new catalog in Databricks
"""

from databricks.sdk import WorkspaceClient
from config import DATABRICKS_PROFILE

def test_catalog_schema(catalog_name, schema_name):
    """Test if catalog/schema exists and has MCP access"""
    
    print(f"\n🧪 Testing {catalog_name}.{schema_name}")
    print("=" * 70)
    
    try:
        workspace_client = WorkspaceClient(profile=DATABRICKS_PROFILE)
        
        # Check if schema exists
        print(f"\n1️⃣ Checking if schema exists...")
        try:
            schema_info = workspace_client.schemas.get(full_name=f"{catalog_name}.{schema_name}")
            print(f"   ✅ Schema exists: {schema_info.full_name}")
            print(f"   Owner: {schema_info.owner}")
        except Exception as e:
            print(f"   ❌ Schema not found: {e}")
            return False
        
        # Check for functions
        print(f"\n2️⃣ Checking for functions...")
        try:
            functions = list(workspace_client.functions.list(
                catalog_name=catalog_name,
                schema_name=schema_name
            ))
            print(f"   ✅ Found {len(functions)} functions")
            for func in functions:
                print(f"      - {func.name}")
        except Exception as e:
            print(f"   ⚠️  No functions yet: {e}")
        
        # Test MCP URL
        print(f"\n3️⃣ MCP URL will be:")
        workspace_hostname = "adb-984752964297111.11.azuredatabricks.net"
        mcp_url = f"https://{workspace_hostname}/api/2.0/mcp/functions/{catalog_name}/{schema_name}"
        print(f"   {mcp_url}")
        
        # Test MCP connection
        print(f"\n4️⃣ Testing MCP connection...")
        try:
            from databricks_mcp import DatabricksMCPClient
            mcp_client = DatabricksMCPClient(
                server_url=mcp_url,
                workspace_client=workspace_client
            )
            print(f"   ✅ MCP client created successfully!")
            
            # Try to list tools
            try:
                tools = mcp_client.list_tools()
                print(f"   ✅ MCP server responding! Found {len(list(tools))} tools")
                return True
            except Exception as e:
                print(f"   ⚠️  MCP server not responding yet: {e}")
                print(f"   Note: Create functions first, then test again")
                return False
                
        except Exception as e:
            print(f"   ❌ MCP client creation failed: {e}")
            return False
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    import sys
    
    print("🔧 New Catalog/Schema MCP Test")
    print("=" * 70)
    
    if len(sys.argv) >= 3:
        catalog = sys.argv[1]
        schema = sys.argv[2]
    else:
        print("\nUsage: python test_new_catalog.py <catalog_name> <schema_name>")
        print("\nExample:")
        print("  python test_new_catalog.py rtpa_test_catalog pa_schema")
        print("\nOr test existing:")
        catalog = input("\nEnter catalog name (default: my_catalog): ").strip() or "my_catalog"
        schema = input("Enter schema name (default: payor_pa): ").strip() or "payor_pa"
    
    success = test_catalog_schema(catalog, schema)
    
    print("\n" + "=" * 70)
    if success:
        print("✅ SUCCESS! MCP server is working for this catalog/schema")
        print(f"\nUpdate your config.py:")
        print(f'   CATALOG_NAME = "{catalog}"')
        print(f'   SCHEMA_NAME = "{schema}"')
    else:
        print("⚠️  MCP server not responding yet")
        print("\nNext steps:")
        print("1. Create UC Functions in this schema")
        print("2. Wait a few minutes for MCP server to register")
        print("3. Run this test again")
    print("=" * 70)




