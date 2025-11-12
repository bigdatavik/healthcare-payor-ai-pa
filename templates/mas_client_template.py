"""
Template for MAS (Multi-Agent Supervisor) Client
Use this pattern for integrating with Databricks MAS endpoints

USAGE:
1. Copy this file to your project
2. Update config.py with your endpoint details
3. Use get_mas_client() to initialize
4. Call query_mas() to interact with MAS
"""

import os
import json
from typing import Dict, List, Any, Optional
from databricks.sdk import WorkspaceClient

# Make streamlit optional for testing
try:
    import streamlit as st
    HAS_STREAMLIT = True
except ImportError:
    HAS_STREAMLIT = False
    class DummySt:
        @staticmethod
        def error(msg): print(f"ERROR: {msg}")
        @staticmethod
        def warning(msg): print(f"WARNING: {msg}")
    st = DummySt()


class MASClient:
    """
    Client for interacting with Multi-Agent Supervisor endpoint
    
    BEST PRACTICE: Use workspace_client.api_client.do() for MAS calls
    - Handles authentication automatically (local + cloud)
    - Returns full response content
    - No proxy issues
    - Works across SDK versions
    """
    
    def __init__(
        self,
        workspace_hostname: str,
        mas_endpoint_name: str,
        mas_model_name: str,
        profile: str = "DEFAULT_azure"
    ):
        """
        Initialize MAS client
        
        Args:
            workspace_hostname: Databricks workspace hostname (can be empty for auto-detect)
            mas_endpoint_name: MAS serving endpoint name
            mas_model_name: Model identifier for MAS endpoint
            profile: Databricks CLI profile name (use "" for cloud auto-detect)
        """
        self.workspace_hostname = workspace_hostname
        self.mas_endpoint_name = mas_endpoint_name
        self.mas_model_name = mas_model_name
        self.profile = profile
        
        # Initialize workspace client
        if profile == "auto-detect" or not profile or profile == "":
            # In cloud environments (Databricks Apps), let SDK auto-detect
            self.workspace_client = WorkspaceClient()
        else:
            # In local environments, use profile from ~/.databrickscfg
            self.workspace_client = WorkspaceClient(profile=profile)
        
        # Get hostname from workspace client if needed
        if not workspace_hostname or workspace_hostname == "auto-detect":
            try:
                self.workspace_hostname = self.workspace_client.config.host.replace("https://", "")
            except:
                self.workspace_hostname = workspace_hostname
        
        # Get authentication token for health checks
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
    
    def query_mas(
        self,
        query: str,
        conversation_history: Optional[List[Dict[str, str]]] = None
    ) -> Dict[str, Any]:
        """
        Query the MAS endpoint using SDK's authenticated API client
        
        BEST PRACTICE: This method uses workspace_client.api_client.do()
        which provides:
        - Automatic authentication for local and cloud
        - Full response content (not just metadata)
        - No proxy interference
        
        Args:
            query: Natural language query
            conversation_history: Optional list of previous messages for context
            
        Returns:
            Dictionary containing query results with keys:
            - success: bool
            - query: str
            - result: str (the actual response text)
            - tool_used: str
            - error: str (only if success=False)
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
            
            # CRITICAL: Use SDK's low-level API client with do()
            # This handles authentication for both local and cloud
            endpoint_path = f"/serving-endpoints/{self.mas_endpoint_name}/invocations"
            
            payload = {
                "input": input_messages  # NOTE: "input" not "inputs" (singular!)
            }
            
            # Make authenticated POST request
            response = self.workspace_client.api_client.do(
                method="POST",
                path=endpoint_path,
                data=json.dumps(payload),
                headers={"Content-Type": "application/json"}
            )
            
            # Response is already a dict
            result = response
            
            # Extract response text from MAS format: output[0].content[0].text
            response_text = None
            
            if "output" in result and len(result.get("output", [])) > 0:
                output = result["output"][0]
                if "content" in output and len(output.get("content", [])) > 0:
                    response_text = output["content"][0].get("text", str(output))
                else:
                    response_text = str(output)
            elif "predictions" in result:
                response_text = result["predictions"][0] if result["predictions"] else str(result)
            else:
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
        """
        Check health status of MAS connection
        
        Returns:
            Dictionary with status information
        """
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


# Example usage and factory function
def get_mas_client(
    workspace_hostname: str = "",
    mas_endpoint_name: str = "",
    mas_model_name: str = "",
    profile: str = "DEFAULT_azure"
) -> MASClient:
    """
    Factory function to get initialized MAS client
    
    For cloud environments (Databricks Apps):
        - Set profile = ""
        - Set workspace_hostname = ""
        - SDK will auto-detect
    
    For local development:
        - Set profile = "DEFAULT_azure" or your profile name
        - Set workspace_hostname to your workspace
    """
    return MASClient(
        workspace_hostname=workspace_hostname,
        mas_endpoint_name=mas_endpoint_name,
        mas_model_name=mas_model_name,
        profile=profile
    )


# Test function
def test_mas_connection():
    """Test MAS connection"""
    print("🧪 Testing MAS Connection...")
    
    # Load from config
    from config import (
        WORKSPACE_HOSTNAME,
        MAS_ENDPOINT_NAME,
        MAS_MODEL_NAME,
        DATABRICKS_PROFILE
    )
    
    client = get_mas_client(
        workspace_hostname=WORKSPACE_HOSTNAME,
        mas_endpoint_name=MAS_ENDPOINT_NAME,
        mas_model_name=MAS_MODEL_NAME,
        profile=DATABRICKS_PROFILE
    )
    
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

