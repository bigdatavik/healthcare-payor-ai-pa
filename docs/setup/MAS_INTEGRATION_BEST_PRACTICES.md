# Multi-Agent Supervisor (MAS) Integration Best Practices

**Last Updated**: November 12, 2025  
**Project**: Healthcare Payor AI - Prior Authorization

---

## Table of Contents
1. [Overview](#overview)
2. [Critical Lessons Learned](#critical-lessons-learned)
3. [Authentication Patterns](#authentication-patterns)
4. [REST API vs SDK Decision Guide](#rest-api-vs-sdk-decision-guide)
5. [Step-by-Step MAS Integration](#step-by-step-mas-integration)
6. [Common Pitfalls & Solutions](#common-pitfalls--solutions)
7. [Testing Checklist](#testing-checklist)
8. [Templates](#templates)

---

## Overview

This document captures best practices for integrating with Databricks Multi-Agent Supervisor (MAS) endpoints in both **local** and **cloud (Databricks Apps)** environments.

### Key Principle
**Use Databricks SDK's low-level API client (`api_client.do()`) for MAS endpoint calls.** This provides:
- ✅ Automatic authentication for both local and cloud
- ✅ No proxy interference
- ✅ Full response content (not just metadata)
- ✅ Version compatibility across SDK releases

---

## Critical Lessons Learned

### ❌ What DOESN'T Work

1. **OpenAI SDK with Proxies**
   - Cloud environments auto-detect proxies
   - `Client.init() got an unexpected keyword argument 'proxies'` error
   - Even clearing environment variables doesn't always work

2. **workspace_client.serving_endpoints.get_open_ai_client()**
   - Not available in all SDK versions
   - Causes `AttributeError: 'ServingEndpointsAPI' object has no attribute 'get_open_ai_client'`

3. **workspace_client.serving_endpoints.query() alone**
   - Returns only metadata, not full response content
   - Misses the actual LLM response text

4. **Direct requests.post() without SDK auth**
   - Fails with `401 Credential was not sent` in Databricks Apps
   - Service principal authentication not handled properly

5. **Wrong parameter name**
   - MAS expects `input=` (singular), not `inputs=` (plural)
   - Results in `Model is missing inputs ['input']` error

### ✅ What WORKS

**Use `workspace_client.api_client.do()` method:**
```python
response = self.workspace_client.api_client.do(
    method="POST",
    path=f"/serving-endpoints/{endpoint_name}/invocations",
    data=json.dumps({"input": messages}),
    headers={"Content-Type": "application/json"}
)
```

This leverages the SDK's internal authenticated HTTP client, works in both local and cloud, and returns full response content.

---

## Authentication Patterns

### Local Development
```python
# Option 1: Use profile from ~/.databrickscfg
workspace_client = WorkspaceClient(profile="DEFAULT_azure")

# Option 2: Auto-detect from environment
workspace_client = WorkspaceClient()
```

### Databricks Apps (Cloud)
```python
# ALWAYS use auto-detection
workspace_client = WorkspaceClient()

# SDK automatically uses the app's service principal
# No need to pass profile, token, or hostname
```

### Configuration Pattern
```python
def __init__(self, profile: str = "DEFAULT_azure"):
    # Handle both local and cloud
    if profile == "auto-detect" or not profile or profile == "":
        self.workspace_client = WorkspaceClient()  # Cloud auto-detect
    else:
        self.workspace_client = WorkspaceClient(profile=profile)  # Local
```

---

## REST API vs SDK Decision Guide

| Scenario | Use This | Why |
|----------|----------|-----|
| **MAS Endpoint Calls** | `workspace_client.api_client.do()` | Handles auth, returns full response |
| **Simple REST endpoints** | `requests` with manual token | Fine for non-Databricks APIs |
| **Databricks workspace operations** | `workspace_client.*` methods | Built-in, type-safe |
| **Testing/debugging** | `curl` with `$DATABRICKS_TOKEN` | Quick validation |

### When to Use Each Method

#### 1. Databricks SDK Low-Level API Client (RECOMMENDED)
```python
response = workspace_client.api_client.do(
    method="POST",
    path="/serving-endpoints/my-endpoint/invocations",
    data=json.dumps(payload),
    headers={"Content-Type": "application/json"}
)
```
**Use for**: MAS endpoints, any Databricks serving endpoint  
**Pros**: Auto-auth, works everywhere, full response  
**Cons**: None

#### 2. requests Library
```python
import requests
response = requests.post(
    url=f"https://{hostname}/serving-endpoints/{endpoint}/invocations",
    headers={
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    },
    json=payload,
    proxies={"http": None, "https": None}  # Disable proxies
)
```
**Use for**: External APIs, quick debugging  
**Pros**: Simple, familiar  
**Cons**: Manual auth, proxy issues in cloud, token management

#### 3. OpenAI SDK
```python
from openai import OpenAI
client = OpenAI(api_key=token, base_url=f"https://{hostname}/serving-endpoints")
response = client.responses.create(model=endpoint, input=messages)
```
**Use for**: NEVER for MAS in Databricks Apps  
**Pros**: Nice API if it works  
**Cons**: Proxy issues, version compatibility, complex troubleshooting

---

## Step-by-Step MAS Integration

### Step 1: Set Up Configuration
```python
# config.py
CATALOG_NAME = "your_catalog"
SCHEMA_NAME = "your_schema"
MAS_ENDPOINT_NAME = "your-mas-endpoint"
DATABRICKS_PROFILE = "DEFAULT_azure"  # For local only
WORKSPACE_HOSTNAME = ""  # Empty for auto-detect
```

### Step 2: Create MAS Client Class
See template in [Templates](#templates) section below.

### Step 3: Grant Permissions
```bash
# Get service principal ID (for Databricks Apps)
databricks apps list | grep your-app-name

# Grant MAS endpoint access
databricks serving-endpoints update-permissions \
  --serving-endpoint-id YOUR_ENDPOINT_ID \
  --principal-id SERVICE_PRINCIPAL_ID \
  --permission-level CAN_QUERY

# Grant catalog access
databricks grants update \
  --securable-type CATALOG \
  --full-name your_catalog \
  --principal your_service_principal \
  --permission USE_CATALOG
```

### Step 4: Configure app.yaml
```yaml
command: ['streamlit', 'run', 'app.py']
env:
  - name: 'CATALOG_NAME'
    value: 'your_catalog'
  - name: 'MAS_ENDPOINT_NAME'
    value: 'your-mas-endpoint'
  - name: 'DATABRICKS_PROFILE'
    value: ''  # Empty for auto-detect
  - name: 'WORKSPACE_HOSTNAME'
    value: ''  # Empty for auto-detect
```

### Step 5: Deploy and Test
```bash
# Upload files
databricks workspace import-dir . /Workspace/Users/your.email/your-app \
  --exclude-pattern 'venv/*' --exclude-pattern '.git/*' --overwrite

# Deploy app
databricks apps deploy your-app --source-code-path /Workspace/Users/your.email/your-app

# Test
curl https://your-app-url
```

---

## Common Pitfalls & Solutions

### Pitfall 1: Old Catalog Name in UC Functions
**Symptom**: `Table 'old_catalog.schema.table' does not exist`  
**Cause**: UC Functions have hardcoded catalog names in their SQL  
**Solution**: Re-run the notebook that creates UC Functions with correct `CATALOG` variable

### Pitfall 2: Wrong File Type in Workspace
**Symptom**: `File does not exist: app.py` in Streamlit  
**Cause**: Files uploaded as `NOTEBOOK` type instead of `FILE`  
**Solution**: Use `databricks workspace import-dir` NOT `databricks workspace import --format SOURCE`

### Pitfall 3: Service Principal Permissions
**Symptom**: `403 Forbidden` or `401 Unauthorized`  
**Cause**: App's service principal lacks permissions  
**Solution**: Grant `CAN_QUERY` on MAS endpoint, `USE_CATALOG`, `USE_SCHEMA`, `SELECT`, `EXECUTE` on UC resources

### Pitfall 4: Proxy Interference
**Symptom**: `Client.init() got an unexpected keyword argument 'proxies'`  
**Cause**: OpenAI SDK auto-detecting corporate proxies  
**Solution**: Don't use OpenAI SDK. Use `workspace_client.api_client.do()` instead

### Pitfall 5: Wrong Parameter Name
**Symptom**: `Model is missing inputs ['input']`  
**Cause**: Using `inputs=` instead of `input=`  
**Solution**: MAS endpoints expect singular `input=`, not plural

### Pitfall 6: Metadata-Only Response
**Symptom**: Getting `{'id': '...', 'served-model-name': '...'}` instead of actual response  
**Cause**: Using `workspace_client.serving_endpoints.query()` which returns metadata  
**Solution**: Use `workspace_client.api_client.do()` for full response content

---

## Testing Checklist

### Local Testing
- [ ] `python -m streamlit run app.py` starts without errors
- [ ] MAS client initializes successfully
- [ ] Test query returns actual response (not just metadata)
- [ ] Check `streamlit.log` for any warnings
- [ ] Verify catalog/schema names are correct

### Cloud Testing (Databricks Apps)
- [ ] App deploys without errors
- [ ] App starts and shows UI
- [ ] Service principal has MAS endpoint permissions
- [ ] Service principal has catalog/schema/table permissions
- [ ] Test query works from cloud app
- [ ] Check app logs for authentication issues
- [ ] Test all three PA scenarios (routine, high-cost, emergency)

### Permission Verification
```bash
# Check MAS endpoint permissions
databricks serving-endpoints get-permissions --serving-endpoint-id ENDPOINT_ID

# Check catalog permissions
databricks grants get --securable-type CATALOG --full-name your_catalog

# Check UC function permissions
databricks grants get --securable-type FUNCTION --full-name your_catalog.schema.function_name
```

---

## Templates

### Template 1: MAS Client Class (Complete)

Save this as `templates/mas_client_template.py`:

```python
"""
Template for MAS (Multi-Agent Supervisor) Client
Use this pattern for integrating with Databricks MAS endpoints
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
```

### Template 2: app.yaml Configuration

Save this as `templates/app.yaml.template`:

```yaml
command: ['streamlit', 'run', 'your_app.py']

# IMPORTANT: Do NOT add --server.port or --server.address
# Databricks Apps handles this automatically

env:
  # Streamlit configuration
  - name: 'STREAMLIT_GATHER_USAGE_STATS'
    value: 'false'
  
  # Catalog and schema names
  - name: 'CATALOG_NAME'
    value: 'your_catalog_name'
  
  - name: 'SCHEMA_NAME'
    value: 'your_schema_name'
  
  # CRITICAL: Set these to empty strings for cloud auto-detection
  - name: 'DATABRICKS_PROFILE'
    value: ''  # Empty = auto-detect in Databricks Apps
  
  - name: 'WORKSPACE_HOSTNAME'
    value: ''  # Empty = auto-detect in Databricks Apps
  
  # MAS endpoint configuration
  - name: 'MAS_ENDPOINT_NAME'
    value: 'your-mas-endpoint-name'
  
  - name: 'MAS_MODEL_NAME'
    value: 'your-mas-endpoint-name'  # Usually same as endpoint name
```

### Template 3: Deployment Script

Save this as `templates/deploy_app.sh`:

```bash
#!/bin/bash

# Databricks App Deployment Script
# This script deploys your Streamlit app to Databricks Apps

set -e  # Exit on error

# Configuration
APP_NAME="your-app-name"
WORKSPACE_PATH="/Workspace/Users/your.email@company.com/${APP_NAME}"
SERVICE_PRINCIPAL_ID="your-service-principal-id"  # Get from: databricks apps list
MAS_ENDPOINT_ID="your-mas-endpoint-id"  # Get from Databricks UI
CATALOG_NAME="your_catalog"
SCHEMA_NAME="your_schema"

echo "🚀 Deploying ${APP_NAME} to Databricks Apps"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Step 1: Upload files to workspace (as FILE type, not NOTEBOOK)
echo "📤 Step 1: Uploading files to workspace..."
databricks workspace import-dir . "${WORKSPACE_PATH}" \
  --exclude-pattern 'venv/*' \
  --exclude-pattern '.git/*' \
  --exclude-pattern '__pycache__/*' \
  --exclude-pattern '*.pyc' \
  --exclude-pattern '.DS_Store' \
  --overwrite

echo "✅ Files uploaded to ${WORKSPACE_PATH}"

# Step 2: Deploy or update app
echo "🔧 Step 2: Deploying app..."
if databricks apps list | grep -q "${APP_NAME}"; then
  echo "Updating existing app..."
  databricks apps update "${APP_NAME}" --source-code-path "${WORKSPACE_PATH}"
else
  echo "Creating new app..."
  databricks apps deploy "${APP_NAME}" --source-code-path "${WORKSPACE_PATH}"
fi

# Wait for deployment
echo "⏳ Waiting for app to start..."
sleep 10

# Step 3: Get service principal ID (if not provided)
if [ "${SERVICE_PRINCIPAL_ID}" == "your-service-principal-id" ]; then
  echo "🔍 Step 3: Getting service principal ID..."
  SERVICE_PRINCIPAL_ID=$(databricks apps list | grep "${APP_NAME}" | awk '{print $3}')
  echo "Service Principal ID: ${SERVICE_PRINCIPAL_ID}"
fi

# Step 4: Grant MAS endpoint permissions
echo "🔐 Step 4: Granting MAS endpoint permissions..."
databricks serving-endpoints update-permissions \
  --serving-endpoint-id "${MAS_ENDPOINT_ID}" \
  --principal-id "${SERVICE_PRINCIPAL_ID}" \
  --permission-level CAN_QUERY

echo "✅ Granted CAN_QUERY on MAS endpoint"

# Step 5: Grant catalog permissions
echo "🔐 Step 5: Granting catalog permissions..."
databricks grants update \
  --securable-type CATALOG \
  --full-name "${CATALOG_NAME}" \
  --principal "${SERVICE_PRINCIPAL_ID}" \
  --permission USE_CATALOG

databricks grants update \
  --securable-type SCHEMA \
  --full-name "${CATALOG_NAME}.${SCHEMA_NAME}" \
  --principal "${SERVICE_PRINCIPAL_ID}" \
  --permission USE_SCHEMA

echo "✅ Granted catalog and schema permissions"

# Step 6: Get app URL
echo "🌐 Step 6: Getting app URL..."
APP_URL=$(databricks apps list | grep "${APP_NAME}" | awk '{print $4}')

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✅ Deployment complete!"
echo "🌐 App URL: ${APP_URL}"
echo "📋 App Name: ${APP_NAME}"
echo "🔑 Service Principal: ${SERVICE_PRINCIPAL_ID}"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "🧪 Test your app:"
echo "   curl ${APP_URL}"
echo ""
echo "📊 View logs:"
echo "   databricks apps logs ${APP_NAME}"
```

---

## Quick Reference Commands

### Deploy App
```bash
# Upload files (as FILE type)
databricks workspace import-dir . /Workspace/Users/you/app --overwrite

# Deploy app
databricks apps deploy app-name --source-code-path /Workspace/Users/you/app

# Update existing app
databricks apps update app-name --source-code-path /Workspace/Users/you/app
```

### Check App Status
```bash
# List apps
databricks apps list

# Get app logs
databricks apps logs app-name

# Get app details
databricks apps get app-name
```

### Grant Permissions
```bash
# MAS endpoint
databricks serving-endpoints update-permissions \
  --serving-endpoint-id ENDPOINT_ID \
  --principal-id SERVICE_PRINCIPAL_ID \
  --permission-level CAN_QUERY

# Catalog
databricks grants update \
  --securable-type CATALOG \
  --full-name catalog_name \
  --principal service_principal_id \
  --permission USE_CATALOG

# Schema
databricks grants update \
  --securable-type SCHEMA \
  --full-name catalog.schema \
  --principal service_principal_id \
  --permission USE_SCHEMA

# UC Functions (repeat for each function)
databricks grants update \
  --securable-type FUNCTION \
  --full-name catalog.schema.function_name \
  --principal service_principal_id \
  --permission EXECUTE
```

### Debug Issues
```bash
# Test MAS endpoint directly
curl https://your-workspace.databricksapps.com/serving-endpoints/mas-endpoint/invocations \
  -X POST \
  -H "Authorization: Bearer $DATABRICKS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"input":[{"role":"user","content":"Hello"}]}'

# Check permissions
databricks serving-endpoints get-permissions --serving-endpoint-id ENDPOINT_ID
databricks grants get --securable-type CATALOG --full-name catalog_name

# View app logs in real-time
databricks apps logs app-name --follow
```

---

## Summary: The Golden Rules

1. **✅ DO**: Use `workspace_client.api_client.do()` for MAS calls
2. **✅ DO**: Set `DATABRICKS_PROFILE=''` in app.yaml for cloud
3. **✅ DO**: Use singular `input=` not plural `inputs=`
4. **✅ DO**: Upload files with `databricks workspace import-dir`
5. **✅ DO**: Grant all permissions to service principal
6. **✅ DO**: Test locally before deploying to cloud
7. **✅ DO**: Check app logs when debugging issues
8. **❌ DON'T**: Use OpenAI SDK in Databricks Apps
9. **❌ DON'T**: Use `workspace_client.serving_endpoints.query()` alone
10. **❌ DON'T**: Hardcode catalog names in UC Functions

---

## Additional Resources

- [Databricks Apps Documentation](https://learn.microsoft.com/en-us/azure/databricks/dev-tools/databricks-apps/)
- [Databricks SDK Python](https://databricks-sdk-py.readthedocs.io/)
- [Agent Bricks Documentation](https://docs.databricks.com/en/generative-ai/agent-framework/index.html)
- [Unity Catalog Functions](https://docs.databricks.com/en/sql/language-manual/sql-ref-syntax-ddl-create-sql-function.html)

---

**Document Maintained By**: Healthcare Payor AI Team  
**Last Tested**: November 12, 2025  
**Status**: ✅ Production-Ready

