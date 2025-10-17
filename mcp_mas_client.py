"""
Multiagent Orchestrator (MAS) Client for Healthcare Payor AI System
Integrates with Databricks MAS endpoint that coordinates Genie, UC Functions, and Knowledge Assistant
"""

import os
from typing import Dict, List, Any, Optional
from openai import OpenAI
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
        if profile == "auto-detect":
            self.workspace_client = WorkspaceClient()
        else:
            self.workspace_client = WorkspaceClient(profile=profile)
        
        # Get hostname from workspace client if needed
        if not workspace_hostname or workspace_hostname == "auto-detect":
            try:
                self.workspace_hostname = self.workspace_client.config.host.replace("https://", "")
            except:
                self.workspace_hostname = workspace_hostname
        
        # Initialize OpenAI client for MAS endpoint
        self.openai_client = None
        self._initialize_openai_client()
    
    def _initialize_openai_client(self):
        """Initialize the OpenAI client for MAS endpoint"""
        try:
            # Get Databricks token
            databricks_token = self._get_databricks_token()
            
            if not databricks_token:
                st.error("❌ Failed to get Databricks token for MAS client")
                return
            
            # Create OpenAI client pointing to Databricks serving endpoint
            base_url = f"https://{self.workspace_hostname}/serving-endpoints"
            
            self.openai_client = OpenAI(
                api_key=databricks_token,
                base_url=base_url
            )
            
        except Exception as e:
            st.error(f"❌ Failed to initialize MAS client: {e}")
            self.openai_client = None
    
    def _get_databricks_token(self) -> Optional[str]:
        """Get Databricks token from environment or workspace client"""
        # Try environment variable first
        token = os.environ.get('DATABRICKS_TOKEN')
        if token:
            return token
        
        # Try to get from workspace client config
        try:
            if hasattr(self.workspace_client.config, 'token'):
                return self.workspace_client.config.token
            elif hasattr(self.workspace_client.config, 'authenticate'):
                # Trigger authentication
                self.workspace_client.config.authenticate()
                if hasattr(self.workspace_client.config, 'token'):
                    return self.workspace_client.config.token
        except Exception as e:
            st.warning(f"⚠️ Could not retrieve token from workspace client: {e}")
        
        return None
    
    def query_mas(self, query: str, conversation_history: Optional[List[Dict[str, str]]] = None) -> Dict[str, Any]:
        """
        Query the MAS endpoint with natural language
        
        Args:
            query: Natural language query
            conversation_history: Optional list of previous messages for context
            
        Returns:
            Dictionary containing query results
        """
        if not self.openai_client:
            return {
                "success": False,
                "error": "MAS client not initialized",
                "query": query
            }
        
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
            
            # Call MAS endpoint using responses API
            response = self.openai_client.responses.create(
                model=self.mas_model_name,
                input=input_messages
            )
            
            # Extract response text
            response_text = response.output[0].content[0].text
            
            return {
                "success": True,
                "query": query,
                "result": response_text,
                "tool_used": "MAS Orchestrator"
            }
            
        except Exception as e:
            return {
                "success": False,
                "error": str(e),
                "query": query,
                "tool_used": "MAS Orchestrator"
            }
    
    def get_health_status(self) -> Dict[str, Any]:
        """Check health status of MAS connection"""
        try:
            if not self.openai_client:
                return {
                    "status": "unhealthy",
                    "error": "OpenAI client not initialized",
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

