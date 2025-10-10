/Users/vik.malhotra/anaconda3/lib/python3.11/site-packages/pandas/core/arrays/masked.py:61: UserWarning: Pandas requires version '1.3.6' or newer of 'bottleneck' (version '1.3.5' currently installed).
  from pandas.core import (

================================================================================
  PRIOR AUTHORIZATION TOOLS TEST SUITE
================================================================================

Configuration:
  Catalog: rtpa_catalog
  Schema: payor_pa
  Workspace: adb-984752964297111.11.azuredatabricks.net
  Genie Space: 01f0a247b824121899e24bfabd8ab29e
  KA Endpoint: ka-497662ab-endpoint

================================================================================
  TEST 1: UC FUNCTIONS
================================================================================

📦 Initializing UC Functions client...
✅ Client initialized

🔍 Test 1.1: Check PA Eligibility

Eligibility Check: ✅ SUCCESS
Data: {'success': True, 'function_name': 'rtpa_catalog__payor_pa__check_pa_eligibility', 'arguments': {'input_member_id': '1001', 'input_service_date': '2025-10-09'}, 'result': [TextContent(type='text', text='{"is_truncated":false,"columns":["is_eligible","plan_type","plan_status","coverage_effective_date","message"],"rows":[[true,"PPO-001","ACTIVE","2024-01-01","Active coverage - eligible for services"]]}', annotations=None, meta=None)], 'tool_used': 'UC Functions MCP'}
--------------------------------------------------------------------------------

🔍 Test 1.2: Get Clinical Guideline

Clinical Guideline: ✅ SUCCESS
Data: {'success': True, 'function_name': 'rtpa_catalog__payor_pa__get_clinical_guideline', 'arguments': {'input_procedure_code': '99213'}, 'result': [TextContent(type='text', text='<Empty output>', annotations=None, meta=None)], 'tool_used': 'UC Functions MCP'}
--------------------------------------------------------------------------------

🔍 Test 1.3: Get Similar PA Cases

Similar Cases: ✅ SUCCESS
Data: {'success': True, 'function_name': 'rtpa_catalog__payor_pa__get_similar_pa_cases', 'arguments': {'input_procedure_code': '99213', 'limit_count': 5}, 'result': [TextContent(type='text', text='<Empty output>', annotations=None, meta=None)], 'tool_used': 'UC Functions MCP'}
--------------------------------------------------------------------------------

🔍 Test 1.4: Get PA Analytics

PA Analytics: ✅ SUCCESS
Data: {'success': True, 'function_name': 'rtpa_catalog__payor_pa__get_pa_analytics', 'arguments': {'start_date': '2025-09-09', 'end_date': '2025-10-09'}, 'result': [TextContent(type='text', text='{"is_truncated":false,"columns":["total_pas","approved","denied","pending_review","avg_decision_time_seconds","auto_approval_rate","cost_savings"],"rows":[[0,null,null,null,null,null,0.0]]}', annotations=None, meta=None)], 'tool_used': 'UC Functions MCP'}
--------------------------------------------------------------------------------

================================================================================
  TEST 2: KNOWLEDGE ASSISTANT
================================================================================

📦 Initializing Knowledge Assistant client...
✅ Client initialized

🔍 Test 2.1: Query PA Policy for Procedure Code

Policy Query: ✅ SUCCESS
Data: {'success': True, 'query': 'What are the prior authorization requirements for office visits?', 'result': 'Error while retrieving information: Unity Catalog entity __databricks_internal_catalog_tiles_arclight_984752964297111.497662ab_a939abc2dc6a485c.ka_497662ab_8622f113_index does not exist.', 'tool_used': 'Knowledge Assistant'}
--------------------------------------------------------------------------------

================================================================================
  TEST 3: GENIE ANALYTICS
================================================================================

📦 Initializing Genie client...
✅ Client initialized

🔍 Test 3.1: Query PA Table

PA Count Query: ✅ SUCCESS
Data: {'success': False, 'error': 'unhandled errors in a TaskGroup (1 sub-exception)', 'query': 'How many records are in rtpa_catalog.payor_pa.prior_authorizations?', 'tool_used': 'Genie MCP'}
--------------------------------------------------------------------------------

🔍 Test 3.2: Query Approval Rates

Approval Rates Query: ✅ SUCCESS
Data: {'success': False, 'error': 'unhandled errors in a TaskGroup (1 sub-exception)', 'query': 'Show me approval rates from rtpa_catalog.payor_pa.prior_authorizations', 'tool_used': 'Genie MCP'}
--------------------------------------------------------------------------------

================================================================================
  TEST SUITE COMPLETED
================================================================================


