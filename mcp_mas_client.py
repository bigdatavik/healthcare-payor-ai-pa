"""
Multiagent Orchestrator (MAS) Client for Healthcare Payor AI System
Integrates with Databricks MAS endpoint that coordinates Genie, UC Functions, and Knowledge Assistant
"""

import os
import json
import requests
from typing import Dict, List, Any, Optional
from databricks.sdk import WorkspaceClient

# Make streamlit optional for testing
try:
    import streamlit as st
    HAS_STREAMLIT = True
except ImportError:
    HAS_STREAMLIT = False
    # Create a dummy st object for testing
    class DummySt:
        @staticmethod
        def error(msg): print(f"ERROR: {msg}")
        @staticmethod
        def warning(msg): print(f"WARNING: {msg}")
    st = DummySt()

class MASClient:
    """Client for interacting with Multiagent Orchestrator endpoint"""
    
    def __init__(self, workspace_hostname: str, mas_endpoint_name: str, mas_model_name: str, profile: str = "DEFAULT_azure"):
        """
        Initialize MAS client
        
        Args:
            workspace_hostname: Databricks workspace hostname
            mas_endpoint_name: MAS serving endpoint name
            mas_model_name: Model identifier for MAS endpoint
            profile: Databricks CLI profile name
        """
        self.workspace_hostname = workspace_hostname
        self.mas_endpoint_name = mas_endpoint_name
        self.mas_model_name = mas_model_name
        self.profile = profile
        
        # Initialize workspace client
        if profile == "auto-detect" or not profile or profile == "":
            # In cloud environments, let SDK auto-detect
            self.workspace_client = WorkspaceClient()
        else:
            self.workspace_client = WorkspaceClient(profile=profile)
        
        # Get hostname from workspace client if needed
        if not workspace_hostname or workspace_hostname == "auto-detect":
            try:
                self.workspace_hostname = self.workspace_client.config.host.replace("https://", "")
            except:
                self.workspace_hostname = workspace_hostname
        
        # Get authentication token for API calls
        self.token = None
        self._get_token()
    
    def _get_token(self):
        """Get authentication token from workspace client"""
        try:
            self.token = self.workspace_client.config.token
            if not self.token:
                # Try to get token from SDK authentication
                self.token = self.workspace_client.config.authenticate()
        except Exception as e:
            st.error(f"❌ Failed to get authentication token: {e}")
            self.token = None
    
    def query_mas(self, query: str, conversation_history: Optional[List[Dict[str, str]]] = None) -> Dict[str, Any]:
        """
        Query the MAS endpoint using SDK's authenticated API client
        
        Args:
            query: Natural language query
            conversation_history: Optional list of previous messages for context
            
        Returns:
            Dictionary containing query results
        """
        try:
            # Build input messages
            input_messages = []
            
            # Add conversation history if provided
            if conversation_history:
                input_messages.extend(conversation_history)
            
            # Add current query
            input_messages.append({
                "role": "user",
                "content": query
            })
            
            # Use SDK's low-level API client (has proper auth for both local and cloud)
            # Make direct POST request using SDK's authenticated session
            endpoint_path = f"/serving-endpoints/{self.mas_endpoint_name}/invocations"
            
            payload = {
                "input": input_messages
            }
            
            # Use SDK's internal do() method which handles authentication
            response = self.workspace_client.api_client.do(
                method="POST",
                path=endpoint_path,
                data=json.dumps(payload),
                headers={"Content-Type": "application/json"}
            )
            
            # Response is already a dict
            result = response
            
            # Match official MAS pattern: collect text from every output and content block, then join.
            # (REST returns dicts; OpenAI SDK uses: " ".join(getattr(c, "text", "") for output in response.output for content in output.content))
            all_text_parts = []
            for output in result.get("output", []):
                for block in (output.get("content", []) if isinstance(output, dict) else []):
                    text = (block.get("text", "") if isinstance(block, dict) else "") or ""
                    if isinstance(text, str) and text.strip():
                        all_text_parts.append(text.strip())
            response_text = " ".join(all_text_parts).strip() if all_text_parts else None
            if response_text is None and result.get("predictions"):
                response_text = result["predictions"][0] if result["predictions"] else str(result)
            if response_text is None:
                response_text = str(result)
            
            return {
                "success": True,
                "query": query,
                "result": response_text,
                "tool_used": "MAS Orchestrator"
            }
            
        except Exception as e:
            # Log detailed error
            error_msg = str(e)
            if HAS_STREAMLIT:
                st.error(f"MAS Query Error: {error_msg}")
            
            return {
                "success": False,
                "error": error_msg,
                "query": query,
                "tool_used": "MAS Orchestrator"
            }
    
    def get_health_status(self) -> Dict[str, Any]:
        """Check health status of MAS connection"""
        try:
            if not self.token:
                return {
                    "status": "unhealthy",
                    "error": "Authentication token not available",
                    "endpoint": self.mas_endpoint_name
                }
            
            # Try a simple test query
            test_result = self.query_mas("Hello, are you working?")
            
            if test_result["success"]:
                return {
                    "status": "healthy",
                    "endpoint": self.mas_endpoint_name,
                    "model": self.mas_model_name,
                    "message": "MAS endpoint is responding"
                }
            else:
                return {
                    "status": "unhealthy",
                    "error": test_result.get("error", "Unknown error"),
                    "endpoint": self.mas_endpoint_name
                }
                
        except Exception as e:
            return {
                "status": "unhealthy",
                "error": str(e),
                "endpoint": self.mas_endpoint_name
            }

# Configuration - Import from config.py
try:
    from config import WORKSPACE_HOSTNAME, DATABRICKS_PROFILE, MAS_ENDPOINT_NAME, MAS_MODEL_NAME
except ImportError:
    # Fallback values if importing fails
    WORKSPACE_HOSTNAME = "adb-984752964297111.11.azuredatabricks.net"
    MAS_ENDPOINT_NAME = "mas-0d37ae7e-endpoint"
    MAS_MODEL_NAME = "mas-0d37ae7e-endpoint"
    DATABRICKS_PROFILE = "DEFAULT_azure"

def get_mas_client() -> MASClient:
    """Get initialized MAS client"""
    return MASClient(
        workspace_hostname=WORKSPACE_HOSTNAME,
        mas_endpoint_name=MAS_ENDPOINT_NAME,
        mas_model_name=MAS_MODEL_NAME,
        profile=DATABRICKS_PROFILE
    )

# Test function
def test_mas_connection():
    """Test MAS connection"""
    print("🧪 Testing MAS Connection...")
    
    client = get_mas_client()
    health = client.get_health_status()
    
    print(f"Status: {health['status']}")
    print(f"Endpoint: {health['endpoint']}")
    
    if health['status'] == 'healthy':
        print(f"Model: {health['model']}")
        print(f"Message: {health['message']}")
        
        # Test a query
        test_query = "What tools do you have access to?"
        result = client.query_mas(test_query)
        print(f"\nTest query result:")
        print(f"Success: {result['success']}")
        if result['success']:
            print(f"Response: {result['result'][:200]}...")
        else:
            print(f"Error: {result.get('error', 'Unknown error')}")
    else:
        print(f"Connection failed: {health.get('error', 'Unknown error')}")

if __name__ == "__main__":
    test_mas_connection()

