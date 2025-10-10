#!/usr/bin/env python3
"""
Test script for Prior Authorization tools
Tests UC Functions, Genie, and Knowledge Assistant with actual PA scenarios
"""
import os
import sys
from datetime import datetime, timedelta

# Suppress Streamlit warnings
os.environ['_STREAMLIT_RUNTIME_PROD'] = ''

from config import (
    CATALOG_NAME, 
    SCHEMA_NAME, 
    DATABRICKS_PROFILE, 
    WORKSPACE_HOSTNAME,
    GENIE_SPACE_ID,
    KNOWLEDGE_ASSISTANT_ENDPOINT_ID
)

from mcp_uc_functions_client import get_uc_functions_mcp_client
from mcp_genie_client import get_genie_mcp_client
from mcp_knowledge_assistant_client import get_knowledge_assistant_mcp_client
from databricks.sdk import WorkspaceClient

def print_section(title):
    """Print a formatted section header"""
    print("\n" + "="*80)
    print(f"  {title}")
    print("="*80)

def print_result(step, success, data):
    """Print formatted result"""
    status = "✅ SUCCESS" if success else "❌ FAILED"
    print(f"\n{step}: {status}")
    print(f"Data: {data}")
    print("-" * 80)

def test_uc_functions():
    """Test UC Functions client with PA scenarios"""
    print_section("TEST 1: UC FUNCTIONS")
    
    try:
        # Initialize client
        print("\n📦 Initializing UC Functions client...")
        uc_client = get_uc_functions_mcp_client()
        print("✅ Client initialized")
        
        # Test 1: Check PA Eligibility
        print("\n🔍 Test 1.1: Check PA Eligibility")
        try:
            result = uc_client.check_pa_eligibility(
                member_id="1001",
                service_date=datetime.now().strftime('%Y-%m-%d')
            )
            print_result("Eligibility Check", result.get('success', False), result)
        except Exception as e:
            print_result("Eligibility Check", False, str(e))
        
        # Test 2: Get Clinical Guideline
        print("\n🔍 Test 1.2: Get Clinical Guideline")
        try:
            result = uc_client.get_clinical_guideline(
                procedure_code="99213"
            )
            print_result("Clinical Guideline", result.get('success', False), result)
        except Exception as e:
            print_result("Clinical Guideline", False, str(e))
        
        # Test 3: Get Similar PA Cases
        print("\n🔍 Test 1.3: Get Similar PA Cases")
        try:
            result = uc_client.get_similar_pa_cases(
                procedure_code="99213",
                limit=5
            )
            print_result("Similar Cases", result.get('success', False), result)
        except Exception as e:
            print_result("Similar Cases", False, str(e))
        
        # Test 4: Get PA Analytics
        print("\n🔍 Test 1.4: Get PA Analytics")
        try:
            result = uc_client.get_pa_analytics(
                start_date=(datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d'),
                end_date=datetime.now().strftime('%Y-%m-%d')
            )
            print_result("PA Analytics", result.get('success', False), result)
        except Exception as e:
            print_result("PA Analytics", False, str(e))
            
    except Exception as e:
        print(f"\n❌ UC Functions test failed: {e}")

def test_knowledge_assistant():
    """Test Knowledge Assistant with PA policy queries"""
    print_section("TEST 2: KNOWLEDGE ASSISTANT")
    
    try:
        # Initialize workspace client
        print("\n📦 Initializing Knowledge Assistant client...")
        if DATABRICKS_PROFILE == "auto-detect":
            workspace_client = WorkspaceClient()
        else:
            workspace_client = WorkspaceClient(profile=DATABRICKS_PROFILE)
        
        ka_client = get_knowledge_assistant_mcp_client(workspace_client)
        print("✅ Client initialized")
        
        # Test: Query PA policies
        print("\n🔍 Test 2.1: Query PA Policy for Procedure Code")
        try:
            result = ka_client.query_knowledge(
                "What are the prior authorization requirements for office visits?"
            )
            print_result("Policy Query", True, result)
        except Exception as e:
            print_result("Policy Query", False, str(e))
            
    except Exception as e:
        print(f"\n❌ Knowledge Assistant test failed: {e}")

def test_genie():
    """Test Genie with PA data analytics"""
    print_section("TEST 3: GENIE ANALYTICS")
    
    try:
        # Initialize client
        print("\n📦 Initializing Genie client...")
        genie_client = get_genie_mcp_client()
        print("✅ Client initialized")
        
        # Test 1: Simple query
        print("\n🔍 Test 3.1: Query PA Table")
        try:
            result = genie_client.query_genie(
                f"How many records are in {CATALOG_NAME}.{SCHEMA_NAME}.prior_authorizations?"
            )
            print_result("PA Count Query", True, result)
        except Exception as e:
            print_result("PA Count Query", False, str(e))
        
        # Test 2: Approval rates query
        print("\n🔍 Test 3.2: Query Approval Rates")
        try:
            result = genie_client.query_genie(
                f"Show me approval rates from {CATALOG_NAME}.{SCHEMA_NAME}.prior_authorizations"
            )
            print_result("Approval Rates Query", True, result)
        except Exception as e:
            print_result("Approval Rates Query", False, str(e))
            
    except Exception as e:
        print(f"\n❌ Genie test failed: {e}")

def main():
    """Run all tests"""
    print("\n" + "="*80)
    print("  PRIOR AUTHORIZATION TOOLS TEST SUITE")
    print("="*80)
    print(f"\nConfiguration:")
    print(f"  Catalog: {CATALOG_NAME}")
    print(f"  Schema: {SCHEMA_NAME}")
    print(f"  Workspace: {WORKSPACE_HOSTNAME}")
    print(f"  Genie Space: {GENIE_SPACE_ID}")
    print(f"  KA Endpoint: {KNOWLEDGE_ASSISTANT_ENDPOINT_ID}")
    
    # Run tests
    test_uc_functions()
    test_knowledge_assistant()
    test_genie()
    
    print_section("TEST SUITE COMPLETED")
    print("\n")

if __name__ == "__main__":
    main()

