#!/usr/bin/env python3
"""
Test all UC Functions in rtpa_catalog.payor_pa
"""

from mcp_uc_functions_client import get_uc_functions_mcp_client
from datetime import date

print("🧪 Testing All UC Functions in rtpa_catalog.payor_pa")
print("=" * 80)

# Initialize client
uc_client = get_uc_functions_mcp_client()

if not uc_client or not uc_client.mcp_client:
    print("❌ MCP client not initialized!")
    exit(1)

print(f"✅ MCP Client connected to: {uc_client.mcp_url}")
print()

# Test 1: check_pa_eligibility
print("=" * 80)
print("TEST 1: check_pa_eligibility")
print("=" * 80)
print("Query: Check eligibility for member 1001 on 2024-10-15")
result1 = uc_client.call_function(
    "rtpa_catalog__payor_pa__check_pa_eligibility",
    member_id="1001",
    service_date="2024-10-15"
)
print(f"Success: {result1.get('success')}")
print(f"Tool Used: {result1.get('tool_used')}")
if result1.get('success'):
    print(f"Result: {result1.get('result')}")
else:
    print(f"Error: {result1.get('error')}")
print()

# Test 2: get_clinical_guideline
print("=" * 80)
print("TEST 2: get_clinical_guideline")
print("=" * 80)
print("Query: Get clinical guidelines for procedure 73721 (MRI Knee)")
result2 = uc_client.call_function(
    "rtpa_catalog__payor_pa__get_clinical_guideline",
    procedure_code="73721"
)
print(f"Success: {result2.get('success')}")
print(f"Tool Used: {result2.get('tool_used')}")
if result2.get('success'):
    print(f"Result: {result2.get('result')}")
else:
    print(f"Error: {result2.get('error')}")
print()

# Test 3: get_similar_pa_cases
print("=" * 80)
print("TEST 3: get_similar_pa_cases")
print("=" * 80)
print("Query: Find 5 similar PA cases for procedure 73721")
result3 = uc_client.call_function(
    "rtpa_catalog__payor_pa__get_similar_pa_cases",
    procedure_code="73721",
    limit=5
)
print(f"Success: {result3.get('success')}")
print(f"Tool Used: {result3.get('tool_used')}")
if result3.get('success'):
    print(f"Result: {result3.get('result')}")
else:
    print(f"Error: {result3.get('error')}")
print()

# Test 4: get_pa_analytics
print("=" * 80)
print("TEST 4: get_pa_analytics")
print("=" * 80)
print("Query: Get PA analytics for last 30 days")
result4 = uc_client.call_function(
    "rtpa_catalog__payor_pa__get_pa_analytics",
    start_date="2024-09-01",
    end_date="2024-10-15"
)
print(f"Success: {result4.get('success')}")
print(f"Tool Used: {result4.get('tool_used')}")
if result4.get('success'):
    print(f"Result: {result4.get('result')}")
else:
    print(f"Error: {result4.get('error')}")
print()

# Test 5: submit_pa_request
print("=" * 80)
print("TEST 5: submit_pa_request")
print("=" * 80)
print("Query: Submit PA request for member 1001, procedure 73721")
result5 = uc_client.call_function(
    "rtpa_catalog__payor_pa__submit_pa_request",
    member_id="1001",
    procedure_code="73721",
    diagnosis_code="M25.561"
)
print(f"Success: {result5.get('success')}")
print(f"Tool Used: {result5.get('tool_used')}")
if result5.get('success'):
    print(f"Result: {result5.get('result')}")
else:
    print(f"Error: {result5.get('error')}")
print()

# Summary
print("=" * 80)
print("SUMMARY")
print("=" * 80)
successes = sum([
    result1.get('success', False),
    result2.get('success', False),
    result3.get('success', False),
    result4.get('success', False),
    result5.get('success', False)
])
print(f"Tests Passed: {successes}/5")
print(f"MCP Server: {'✅ Working' if successes > 0 else '❌ Not Working'}")
print("=" * 80)




