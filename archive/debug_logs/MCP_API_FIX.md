# MCP API Parameter Fix

## ✅ Issue Resolved

### **Error:**
```python
TypeError: DatabricksMCPClient.__init__() got an unexpected keyword argument 'mcp_url'
```

### **Root Cause:**
The `DatabricksMCPClient` uses `server_url` as the parameter name, not `mcp_url`.

### **Correct API Signature:**
```python
DatabricksMCPClient(
    server_url: str,
    workspace_client: Optional[WorkspaceClient] = None
)
```

---

## 📝 Fix Applied:

### **Before (❌ Wrong):**
```python
genie_client = DatabricksMCPClient(
    mcp_url=genie_mcp_url,  # ❌ Wrong parameter name
    workspace_client=w
)
```

### **After (✅ Correct):**
```python
genie_client = DatabricksMCPClient(
    server_url=genie_mcp_url,  # ✅ Correct parameter name
    workspace_client=w
)
```

---

## 📚 Correct Usage Examples:

### **For Genie MCP:**
```python
from databricks_mcp import DatabricksMCPClient
from databricks.sdk import WorkspaceClient

# Initialize workspace client
w = WorkspaceClient()

# Genie MCP URL
genie_url = f"https://{WORKSPACE_HOSTNAME}/api/2.0/mcp/genie/{GENIE_SPACE_ID}"

# Create Genie client
genie_client = DatabricksMCPClient(
    server_url=genie_url,
    workspace_client=w
)

# List tools
tools = genie_client.list_tools()

# Call a tool
result = genie_client.call_tool(
    tool_name=tools[0]['name'],
    arguments={"query": "What is the PA approval rate?"}
)
```

### **For UC Functions:**
```python
# UC Functions MCP URL
uc_url = f"https://{WORKSPACE_HOSTNAME}/api/2.0/mcp/functions/{CATALOG}/{SCHEMA}"

# Create UC Functions client
uc_client = DatabricksMCPClient(
    server_url=uc_url,
    workspace_client=w
)

# List tools
tools = uc_client.list_tools()

# Call a tool
result = uc_client.call_tool(
    tool_name="uc_functions__get_member_info",
    arguments={"member_id": "1001"}
)
```

---

## 🔧 Files Updated:

1. ✅ **`notebooks/mcp_tools_demo.ipynb`**
   - Cell 9: Genie client initialization
   - Cell 27: UC Functions client initialization

2. ✅ **`mcp_tools_notebook_demo.py`**
   - `GenieMCPClient.__init__()` 
   - `UCFunctionsMCPClient.__init__()`

---

## 🧪 Testing:

### **Verify the Fix:**
```python
# Should work now!
from databricks_mcp import DatabricksMCPClient
from databricks.sdk import WorkspaceClient

w = WorkspaceClient()

client = DatabricksMCPClient(
    server_url="https://your-workspace/api/2.0/mcp/genie/your-space-id",
    workspace_client=w
)

print("✅ Client initialized successfully!")
```

---

## 📋 Complete Working Example:

```python
from databricks_mcp import DatabricksMCPClient
from databricks.sdk import WorkspaceClient

# Configuration
WORKSPACE_HOSTNAME = "adb-984752964297111.11.azuredatabricks.net"
GENIE_SPACE_ID = "01f0a247b824121899e24bfabd8ab29e"

# Initialize
w = WorkspaceClient()

# Create client with correct parameter name
genie_client = DatabricksMCPClient(
    server_url=f"https://{WORKSPACE_HOSTNAME}/api/2.0/mcp/genie/{GENIE_SPACE_ID}",
    workspace_client=w
)

# List available tools
tools = genie_client.list_tools()
print(f"Available tools: {len(tools)}")
for tool in tools:
    print(f"  - {tool['name']}")

# Query Genie
result = genie_client.call_tool(
    tool_name=tools[0]['name'],
    arguments={"query": "What is the PA approval rate?"}
)
print(f"\nResult: {result}")
```

---

## 🎯 Key Takeaways:

| Parameter | Status |
|-----------|--------|
| `mcp_url` | ❌ Wrong - Causes TypeError |
| `server_url` | ✅ Correct - Works! |

**Remember:** Always use `server_url` when initializing `DatabricksMCPClient`!

---

## 🎉 Status: FIXED

All files have been updated with the correct parameter name. The notebook should now work without TypeErrors!

---

**Last Updated:** October 7, 2025


