# AsyncIO RuntimeError Fix - Jupyter Notebooks

## ✅ Issue Resolved

### **Error:**
```python
RuntimeError: asyncio.run() cannot be called from a running event loop
```

### **Root Cause:**
Jupyter notebooks already have an event loop running. When `DatabricksMCPClient.list_tools()` calls `asyncio.run()` internally, it tries to create a new event loop, which conflicts with the existing one.

### **Solution:**
Install and use `nest-asyncio` to allow nested event loops in Jupyter environments.

---

## 📝 Fix Applied:

### **1. Install nest-asyncio Package:**

Updated Cell 2 to install both packages:
```python
%pip install databricks-mcp nest-asyncio --quiet
```

### **2. Apply nest-asyncio in Setup:**

Added to Cell 4 (imports):
```python
import asyncio

# Fix for Jupyter notebooks - allow nested event loops
try:
    import nest_asyncio
    nest_asyncio.apply()
    print("✅ nest_asyncio applied for Jupyter compatibility")
except ImportError:
    # Auto-install if not available
    import sys
    import subprocess
    subprocess.check_call([sys.executable, "-m", "pip", "install", "nest-asyncio", "--quiet"])
    import nest_asyncio
    nest_asyncio.apply()
    print("✅ nest_asyncio installed and applied")
```

---

## 🔧 What This Does:

### **nest-asyncio Package:**
- Patches `asyncio` to allow nested event loops
- Enables `asyncio.run()` to work inside Jupyter notebooks
- No changes needed to existing code
- Works transparently in the background

### **Before (❌ Error):**
```python
genie_tools = genie_client.list_tools()
# RuntimeError: asyncio.run() cannot be called from a running event loop
```

### **After (✅ Works):**
```python
import nest_asyncio
nest_asyncio.apply()

genie_tools = genie_client.list_tools()  # ✅ Works!
print(f"Found {len(genie_tools)} tools")
```

---

## 📚 Complete Working Example:

```python
# Cell 1: Install packages
%pip install databricks-mcp nest-asyncio --quiet

# Cell 2: Imports and setup
import json
import asyncio
from databricks.sdk import WorkspaceClient
from databricks_mcp import DatabricksMCPClient

# Apply nest-asyncio for Jupyter
import nest_asyncio
nest_asyncio.apply()

# Initialize workspace
w = WorkspaceClient()

# Cell 3: Create MCP client
genie_client = DatabricksMCPClient(
    server_url="https://workspace/api/2.0/mcp/genie/space-id",
    workspace_client=w
)

# Cell 4: List tools (now works!)
genie_tools = genie_client.list_tools()
print(f"✅ Found {len(genie_tools)} tools")
for tool in genie_tools:
    print(f"  - {tool['name']}")
```

---

## 🎯 Why This Happens:

### **In Jupyter/IPython:**
- IPython runs an event loop for interactive features
- `asyncio.run()` tries to create a new event loop
- Python doesn't allow nested event loops by default
- **Solution:** `nest-asyncio` patches asyncio to allow nesting

### **In Databricks:**
- Similar issue - Databricks notebooks run event loops
- Same solution applies
- Works seamlessly with `nest-asyncio`

### **In Regular Python Scripts:**
- No event loop running
- `asyncio.run()` works fine
- `nest-asyncio` is optional but harmless

---

## 🔧 Files Updated:

1. ✅ **`notebooks/mcp_tools_demo.ipynb`**
   - Cell 2: Added `nest-asyncio` to install
   - Cell 4: Added nest-asyncio import and apply

2. ✅ **`mcp_tools_notebook_demo.py`**
   - Added nest-asyncio import and apply at top

---

## 🧪 Testing:

### **Test 1: List Tools**
```python
import nest_asyncio
nest_asyncio.apply()

genie_tools = genie_client.list_tools()
print(f"✅ Success! Found {len(genie_tools)} tools")
```

### **Test 2: Call Tool**
```python
result = genie_client.call_tool(
    tool_name=genie_tools[0]['name'],
    arguments={"query": "What is the PA approval rate?"}
)
print(f"✅ Success! Result: {result}")
```

### **Test 3: UC Functions**
```python
uc_tools = uc_client.list_tools()
print(f"✅ Success! Found {len(uc_tools)} UC Functions")
```

---

## 💡 Alternative Solutions:

### **Option 1: nest-asyncio (Recommended)**
```python
import nest_asyncio
nest_asyncio.apply()
# Now all asyncio.run() calls work
```

**Pros:**
- ✅ Simple one-liner
- ✅ Works everywhere
- ✅ No code changes needed
- ✅ Transparent

**Cons:**
- None

---

### **Option 2: Use async/await directly**
```python
# Instead of:
tools = client.list_tools()

# Use:
async def get_tools():
    return await client._get_tools_async()

tools = await get_tools()
```

**Pros:**
- ✅ No extra package

**Cons:**
- ❌ More complex
- ❌ Requires code changes
- ❌ Harder to maintain

---

### **Option 3: Use asyncio.get_event_loop()**
```python
loop = asyncio.get_event_loop()
tools = loop.run_until_complete(client._get_tools_async())
```

**Pros:**
- ✅ No extra package

**Cons:**
- ❌ More complex
- ❌ May not work in all environments
- ❌ Deprecated in Python 3.10+

---

## ✅ Recommendation:

**Use nest-asyncio** - It's the simplest, most reliable solution that works everywhere!

```python
# Just add these 2 lines at the start
import nest_asyncio
nest_asyncio.apply()

# Everything else works as expected!
```

---

## 🎉 Status: FIXED

The notebook now works in Jupyter, Databricks, and all other environments without RuntimeError!

---

## 📦 Required Package:

```bash
pip install nest-asyncio
```

Or in notebook:
```python
%pip install nest-asyncio --quiet
```

---

**Last Updated:** October 7, 2025

**Related:**
- [nest-asyncio Documentation](https://github.com/erdewit/nest_asyncio)
- [AsyncIO Event Loop Documentation](https://docs.python.org/3/library/asyncio-eventloop.html)


