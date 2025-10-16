"""
Unity Catalog Functions MCP Server Integration for Healthcare Payor AI System
Implements managed MCP server for UC functions

⚠️ DEPRECATED: This module is deprecated. Use mcp_mas_client.py instead.
The Multiagent Orchestrator (MAS) now handles Genie, UC Functions, and Knowledge Assistant
in a unified orchestration layer.

Kept for reference only.
"""

import os
import json
from typing import Dict, List, Any, Optional
from databricks.sdk import WorkspaceClient
from databricks_mcp import DatabricksMCPClient
import streamlit as st

class UCFunctionsMCPClient:
    """Client for interacting with Unity Catalog Functions managed MCP server"""
    
    def __init__(self, workspace_hostname: str, catalog: str, schema: str, profile: str = "DEFAULT_azure"):
        """
        Initialize UC Functions MCP client
        
        Args:
            workspace_hostname: Databricks workspace hostname
            catalog: Unity Catalog name
            schema: Schema name containing UC functions
            profile: Databricks CLI profile name
        """
        self.workspace_hostname = workspace_hostname
        self.catalog = catalog
        self.schema = schema
        self.profile = profile
        self.mcp_url = f"https://{workspace_hostname}/api/2.0/mcp/functions/{catalog}/{schema}"
        
        # Initialize workspace client
        if profile == "auto-detect":
            # In cloud environments, let the SDK auto-detect the profile
            self.workspace_client = WorkspaceClient()
        else:
            self.workspace_client = WorkspaceClient(profile=profile)
        
        # In cloud environments, get hostname from workspace client if not provided
        if not workspace_hostname or workspace_hostname == "auto-detect":
            try:
                # Try to get hostname from workspace client (works in cloud environments)
                self.workspace_hostname = self.workspace_client.config.host
                self.mcp_url = f"https://{self.workspace_hostname}/api/2.0/mcp/functions/{catalog}/{schema}"
            except:
                # Fallback to provided hostname
                self.workspace_hostname = workspace_hostname
                self.mcp_url = f"https://{workspace_hostname}/api/2.0/mcp/functions/{catalog}/{schema}"
        
        # Initialize MCP client
        self.mcp_client = None
        self._initialize_mcp_client()
    
    def _initialize_mcp_client(self):
        """Initialize the MCP client connection"""
        try:
            self.mcp_client = DatabricksMCPClient(
                server_url=self.mcp_url,
                workspace_client=self.workspace_client
            )
            # Status messages removed - check sidebar for MCP status
            # For non-Streamlit contexts (e.g., tests), print to console
            try:
                import streamlit
            except:
                print(f"✅ Connected to UC Functions MCP server: {self.mcp_url}")
        except Exception as e:
            try:
                st.error(f"❌ Failed to connect to UC Functions MCP server: {e}")
            except:
                print(f"❌ Failed to connect to UC Functions MCP server: {e}")
            self.mcp_client = None
    
    def list_tools(self) -> List[Dict[str, Any]]:
        """List available UC functions from MCP server"""
        if not self.mcp_client:
            return []
        
        try:
            tools = self.mcp_client.list_tools()
            return [{"name": tool.name, "description": tool.description} for tool in tools]
        except Exception as e:
            # Silently fail - status available in sidebar
            return []
    
    def call_function(self, function_name: str, **kwargs) -> Dict[str, Any]:
        """
        Call a Unity Catalog function through MCP server or direct call
        
        Args:
            function_name: Name of the UC function to call
            **kwargs: Arguments for the function
            
        Returns:
            Dictionary containing function results
        """
        # Try MCP client first
        if self.mcp_client:
            try:
                result = self.mcp_client.call_tool(function_name, kwargs)
                
                return {
                    "success": True,
                    "function_name": function_name,
                    "arguments": kwargs,
                    "result": result.content if hasattr(result, 'content') else str(result),
                    "tool_used": "UC Functions MCP"
                }
            except Exception as e:
                # Silently fallback to direct connection
                pass
        
        # Fallback to direct UC function call
        try:
            # Extract function name without catalog.schema prefix
            simple_function_name = function_name.split('__')[-1]
            full_function_name = f"{self.catalog}.{self.schema}.{simple_function_name}"
            
            # Call function directly
            result = self.workspace_client.functions.call_function(
                function_name=full_function_name,
                arguments=kwargs
            )
            
            return {
                "success": True,
                "function_name": function_name,
                "arguments": kwargs,
                "result": result,
                "tool_used": "UC Functions Direct"
            }
        except Exception as e:
            return {
                "success": False,
                "error": f"Unable to retrieve data from UC Functions. {str(e)}",
                "function_name": function_name,
                "arguments": kwargs,
                "tool_used": "UC Functions (Unavailable)"
            }
    
    def lookup_member(self, input_id: str) -> Dict[str, Any]:
        """Lookup member information using UC function"""
        function_name = f"{self.catalog}__{self.schema}__lookup_member"
        return self.call_function(function_name, input_id=input_id)
    
    def lookup_claims(self, member_id: str) -> Dict[str, Any]:
        """Lookup claims for a member using UC function"""
        function_name = f"{self.catalog}__{self.schema}__lookup_claims"
        return self.call_function(function_name, input_id=member_id)
    
    def lookup_providers(self, specialty_filter: str = None) -> Dict[str, Any]:
        """Lookup providers using UC function"""
        function_name = f"{self.catalog}__{self.schema}__lookup_providers"
        kwargs = {"specialty_filter": specialty_filter} if specialty_filter else {}
        return self.call_function(function_name, **kwargs)
    
    def check_pa_eligibility(self, member_id: str, service_date: str) -> Dict[str, Any]:
        """Check PA eligibility for a member on a specific date"""
        function_name = f"{self.catalog}__{self.schema}__check_pa_eligibility"
        return self.call_function(function_name, input_member_id=member_id, input_service_date=service_date)
    
    def get_clinical_guideline(self, procedure_code: str) -> Dict[str, Any]:
        """Get clinical guideline for a procedure code"""
        function_name = f"{self.catalog}__{self.schema}__get_clinical_guideline"
        return self.call_function(function_name, input_procedure_code=procedure_code)
    
    def get_similar_pa_cases(self, procedure_code: str, limit: int = 5) -> Dict[str, Any]:
        """Get similar PA cases for a procedure code"""
        function_name = f"{self.catalog}__{self.schema}__get_similar_pa_cases"
        return self.call_function(function_name, input_procedure_code=procedure_code, limit_count=limit)
    
    def get_pa_analytics(self, start_date: str, end_date: str) -> Dict[str, Any]:
        """Get PA analytics for a date range"""
        function_name = f"{self.catalog}__{self.schema}__get_pa_analytics"
        return self.call_function(function_name, start_date=start_date, end_date=end_date)
    
    def submit_pa_request(self, member_id: str, procedure_code: str) -> Dict[str, Any]:
        """Submit a new PA request"""
        function_name = f"{self.catalog}__{self.schema}__submit_pa_request"
        return self.call_function(function_name, input_member_id=member_id, input_procedure_code=procedure_code)
    
    def get_health_status(self) -> Dict[str, Any]:
        """Check health status of UC Functions MCP connection"""
        try:
            tools = self.list_tools()
            return {
                "status": "healthy" if tools else "unhealthy",
                "mcp_url": self.mcp_url,
                "catalog": self.catalog,
                "schema": self.schema,
                "functions_count": len(tools),
                "functions": [tool["name"] for tool in tools]
            }
        except Exception as e:
            return {
                "status": "unhealthy",
                "error": str(e),
                "mcp_url": self.mcp_url
            }

def create_uc_functions_tools_for_langchain(uc_client: UCFunctionsMCPClient):
    """
    Create LangChain tool wrappers for UC Functions MCP client
    
    Args:
        uc_client: Initialized UCFunctionsMCPClient instance
        
    Returns:
        List of LangChain tools for UC functions
    """
    from langchain.tools import BaseTool
    from pydantic import BaseModel, Field
    
    class MemberLookupInput(BaseModel):
        input_id: str = Field(description="Member ID to lookup")
    
    class ClaimsLookupInput(BaseModel):
        member_id: str = Field(description="Member ID to lookup claims for")
    
    class ProvidersLookupInput(BaseModel):
        specialty_filter: str = Field(description="Provider specialty to filter by", default="")
    
    class CheckPAEligibilityInput(BaseModel):
        member_id: str = Field(description="Member ID to check eligibility for")
        service_date: str = Field(description="Service date in YYYY-MM-DD format")
    
    class GetClinicalGuidelineInput(BaseModel):
        procedure_code: str = Field(description="Procedure code (CPT) to get guidelines for")
    
    class GetSimilarPACasesInput(BaseModel):
        procedure_code: str = Field(description="Procedure code (CPT) to find similar cases for")
        limit: int = Field(description="Maximum number of cases to return", default=5)
    
    class GetPAAnalyticsInput(BaseModel):
        start_date: str = Field(description="Start date for analytics in YYYY-MM-DD format")
        end_date: str = Field(description="End date for analytics in YYYY-MM-DD format")
    
    class SubmitPARequestInput(BaseModel):
        member_id: str = Field(description="Member ID for PA request")
        procedure_code: str = Field(description="Procedure code (CPT) for PA request")
    
    class UCMemberLookupTool(BaseTool):
        name: str = f"{uc_client.catalog}__{uc_client.schema}__lookup_member"
        description: str = f"Returns member information from {uc_client.catalog}.{uc_client.schema}.pa_members table"
        args_schema: type[BaseModel] = MemberLookupInput
        
        def _run(self, input_id: str) -> str:
            result = uc_client.lookup_member(input_id)
            if result["success"]:
                return result["result"]
            else:
                return f"Error: {result['error']}"
    
    class UCClaimsLookupTool(BaseTool):
        name: str = f"{uc_client.catalog}__{uc_client.schema}__lookup_claims"
        description: str = f"Returns prior authorization claims for a member from {uc_client.catalog}.{uc_client.schema}.prior_authorizations table"
        args_schema: type[BaseModel] = ClaimsLookupInput
        
        def _run(self, member_id: str) -> str:
            result = uc_client.lookup_claims(member_id)
            if result["success"]:
                return result["result"]
            else:
                return f"Error: {result['error']}"
    
    class UCProvidersLookupTool(BaseTool):
        name: str = f"{uc_client.catalog}__{uc_client.schema}__lookup_providers"
        description: str = f"Returns providers by specialty from {uc_client.catalog}.{uc_client.schema}.pa_providers table"
        args_schema: type[BaseModel] = ProvidersLookupInput
        
        def _run(self, specialty_filter: str = "") -> str:
            result = uc_client.lookup_providers(specialty_filter)
            if result["success"]:
                return result["result"]
            else:
                return f"Error: {result['error']}"
    
    class UCCheckPAEligibilityTool(BaseTool):
        name: str = f"{uc_client.catalog}__{uc_client.schema}__check_pa_eligibility"
        description: str = "Check if a member is eligible for service on a specific date. Returns eligibility status, plan type, and coverage dates."
        args_schema: type[BaseModel] = CheckPAEligibilityInput
        
        def _run(self, member_id: str, service_date: str) -> str:
            result = uc_client.check_pa_eligibility(member_id, service_date)
            if result["success"]:
                return result["result"]
            else:
                return f"Error: {result['error']}"
    
    class UCGetClinicalGuidelineTool(BaseTool):
        name: str = f"{uc_client.catalog}__{uc_client.schema}__get_clinical_guideline"
        description: str = "Get clinical guidelines and approval criteria for a specific procedure code (CPT). Returns guideline details and whether review is required."
        args_schema: type[BaseModel] = GetClinicalGuidelineInput
        
        def _run(self, procedure_code: str) -> str:
            result = uc_client.get_clinical_guideline(procedure_code)
            if result["success"]:
                return result["result"]
            else:
                return f"Error: {result['error']}"
    
    class UCGetSimilarPACasesTool(BaseTool):
        name: str = f"{uc_client.catalog}__{uc_client.schema}__get_similar_pa_cases"
        description: str = "Find similar prior authorization cases for a procedure code. Returns past cases with decisions and approval reasons."
        args_schema: type[BaseModel] = GetSimilarPACasesInput
        
        def _run(self, procedure_code: str, limit: int = 5) -> str:
            result = uc_client.get_similar_pa_cases(procedure_code, limit)
            if result["success"]:
                return result["result"]
            else:
                return f"Error: {result['error']}"
    
    class UCGetPAAnalyticsTool(BaseTool):
        name: str = f"{uc_client.catalog}__{uc_client.schema}__get_pa_analytics"
        description: str = "Get prior authorization analytics for a date range. Returns metrics like approval rate, average decision time, and auto-approval rate."
        args_schema: type[BaseModel] = GetPAAnalyticsInput
        
        def _run(self, start_date: str, end_date: str) -> str:
            result = uc_client.get_pa_analytics(start_date, end_date)
            if result["success"]:
                return result["result"]
            else:
                return f"Error: {result['error']}"
    
    class UCSubmitPARequestTool(BaseTool):
        name: str = f"{uc_client.catalog}__{uc_client.schema}__submit_pa_request"
        description: str = "Generate a new PA ID for submitting a prior authorization request. Returns a unique PA identifier."
        args_schema: type[BaseModel] = SubmitPARequestInput
        
        def _run(self, member_id: str, procedure_code: str) -> str:
            result = uc_client.submit_pa_request(member_id, procedure_code)
            if result["success"]:
                return result["result"]
            else:
                return f"Error: {result['error']}"
    
    return [
        UCMemberLookupTool(), 
        UCClaimsLookupTool(), 
        UCProvidersLookupTool(),
        UCCheckPAEligibilityTool(),
        UCGetClinicalGuidelineTool(),
        UCGetSimilarPACasesTool(),
        UCGetPAAnalyticsTool(),
        UCSubmitPARequestTool()
    ]

# Configuration - Import from config.py
try:
    from config import WORKSPACE_HOSTNAME, CATALOG_NAME, SCHEMA_NAME, DATABRICKS_PROFILE
    CATALOG = CATALOG_NAME
    SCHEMA = SCHEMA_NAME
except ImportError:
    # Fallback values if importing fails
    WORKSPACE_HOSTNAME = "adb-984752964297111.11.azuredatabricks.net"
    CATALOG = "my_catalog"
    SCHEMA = "payer_silver"
    DATABRICKS_PROFILE = "DEFAULT_azure"

def get_uc_functions_mcp_client() -> UCFunctionsMCPClient:
    """Get initialized UC Functions MCP client"""
    return UCFunctionsMCPClient(
        workspace_hostname=WORKSPACE_HOSTNAME,
        catalog=CATALOG,
        schema=SCHEMA,
        profile=DATABRICKS_PROFILE
    )

# Test function
def test_uc_functions_connection():
    """Test UC Functions MCP connection"""
    print("🧪 Testing UC Functions MCP Connection...")
    
    client = get_uc_functions_mcp_client()
    health = client.get_health_status()
    
    print(f"Status: {health['status']}")
    print(f"MCP URL: {health['mcp_url']}")
    print(f"Catalog: {health['catalog']}, Schema: {health['schema']}")
    
    if health['status'] == 'healthy':
        print(f"Available functions: {health['functions']}")
        
        # Test member lookup
        result = client.lookup_member("1001")
        print(f"Member lookup test: {result}")
    else:
        print(f"Connection failed: {health.get('error', 'Unknown error')}")

if __name__ == "__main__":
    test_uc_functions_connection()
