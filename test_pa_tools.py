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

from mcp_mas_client import get_mas_client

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

def test_mas_data_queries():
    """Test MAS client with PA data queries (via UC Functions)"""
    print_section("TEST 1: MAS DATA QUERIES")
    
    try:
        # Initialize client
        print("\n📦 Initializing MAS client...")
        mas_client = get_mas_client()
        print("✅ Client initialized")
        
        # Test 1: Check PA Eligibility
        print("\n🔍 Test 1.1: Check PA Eligibility")
        try:
            query = f"Check prior authorization eligibility for member ID 1001 for service date {datetime.now().strftime('%Y-%m-%d')}"
            result = mas_client.query_mas(query)
            print_result("Eligibility Check", result.get('success', False), result)
        except Exception as e:
            print_result("Eligibility Check", False, str(e))
        
        # Test 2: Get Clinical Guideline
        print("\n🔍 Test 1.2: Get Clinical Guideline")
        try:
            query = "Get clinical guidelines for procedure code 99213"
            result = mas_client.query_mas(query)
            print_result("Clinical Guideline", result.get('success', False), result)
        except Exception as e:
            print_result("Clinical Guideline", False, str(e))
        
        # Test 3: Get Similar PA Cases
        print("\n🔍 Test 1.3: Get Similar PA Cases")
        try:
            query = "Find similar prior authorization cases for procedure code 99213, limit to 5 cases"
            result = mas_client.query_mas(query)
            print_result("Similar Cases", result.get('success', False), result)
        except Exception as e:
            print_result("Similar Cases", False, str(e))
        
        # Test 4: Get PA Analytics
        print("\n🔍 Test 1.4: Get PA Analytics")
        try:
            start_date = (datetime.now() - timedelta(days=30)).strftime('%Y-%m-%d')
            end_date = datetime.now().strftime('%Y-%m-%d')
            query = f"Get prior authorization analytics from {start_date} to {end_date}"
            result = mas_client.query_mas(query)
            print_result("PA Analytics", result.get('success', False), result)
        except Exception as e:
            print_result("PA Analytics", False, str(e))
            
    except Exception as e:
        print(f"\n❌ MAS data queries test failed: {e}")

def test_mas_policy_queries():
    """Test MAS client with PA policy queries (via Knowledge Assistant)"""
    print_section("TEST 2: MAS POLICY QUERIES")
    
    try:
        # Initialize MAS client
        print("\n📦 Initializing MAS client...")
        mas_client = get_mas_client()
        print("✅ Client initialized")
        
        # Test: Query PA policies
        print("\n🔍 Test 2.1: Query PA Policy for Procedure Code")
        try:
            query = "What are the prior authorization requirements for office visits?"
            result = mas_client.query_mas(query)
            print_result("Policy Query", result.get('success', False), result)
        except Exception as e:
            print_result("Policy Query", False, str(e))
            
    except Exception as e:
        print(f"\n❌ MAS policy queries test failed: {e}")

def test_mas_analytics():
    """Test MAS client with PA data analytics (via Genie)"""
    print_section("TEST 3: MAS ANALYTICS")
    
    try:
        # Initialize client
        print("\n📦 Initializing MAS client...")
        mas_client = get_mas_client()
        print("✅ Client initialized")
        
        # Test 1: Simple query
        print("\n🔍 Test 3.1: Query PA Table")
        try:
            query = f"How many records are in {CATALOG_NAME}.{SCHEMA_NAME}.prior_authorizations?"
            result = mas_client.query_mas(query)
            print_result("PA Count Query", result.get('success', False), result)
        except Exception as e:
            print_result("PA Count Query", False, str(e))
        
        # Test 2: Approval rates query
        print("\n🔍 Test 3.2: Query Approval Rates")
        try:
            query = f"Show me approval rates from {CATALOG_NAME}.{SCHEMA_NAME}.prior_authorizations"
            result = mas_client.query_mas(query)
            print_result("Approval Rates Query", result.get('success', False), result)
        except Exception as e:
            print_result("Approval Rates Query", False, str(e))
            
    except Exception as e:
        print(f"\n❌ MAS analytics test failed: {e}")

def main():
    """Run all tests"""
    print("\n" + "="*80)
    print("  PRIOR AUTHORIZATION TOOLS TEST SUITE (MAS)")
    print("="*80)
    print(f"\nConfiguration:")
    print(f"  Catalog: {CATALOG_NAME}")
    print(f"  Schema: {SCHEMA_NAME}")
    print(f"  Workspace: {WORKSPACE_HOSTNAME}")
    print(f"  Using: Multiagent Orchestrator (MAS)")
    
    # Run tests
    test_mas_data_queries()
    test_mas_policy_queries()
    test_mas_analytics()
    
    print_section("TEST SUITE COMPLETED")
    print("\n")

if __name__ == "__main__":
    main()

