# MCP Tools in Databricks Notebooks

Complete guide for calling Genie, Knowledge Assistant, and UC Functions MCP servers from Databricks notebooks.

---

## 📋 **Quick Start**

### **Option 1: Use the Python Module** (Recommended)

1. **Upload the module** to your Databricks workspace:
   ```python
   # Upload mcp_tools_notebook_demo.py to your workspace or DBFS
   ```

2. **Import and use in notebook**:
   ```python
   # Import the module
   from mcp_tools_notebook_demo import *
   
   # Test all MCP tools
   quick_test_all()
   
   # Process a single PA
   result = process_single_pa()
   
   # Get AI-powered decision
   decision = get_ai_decision()
   
   # Batch process multiple PAs
   results = batch_process_pas()
   ```

### **Option 2: Copy-Paste Code Sections**

Copy relevant sections from `mcp_tools_notebook_demo.py` into your notebook cells.

---

## 🔧 **Individual MCP Clients**

### **1. Genie MCP Client**

```python
from mcp_tools_notebook_demo import GenieMCPClient

# Initialize
genie = GenieMCPClient()

# Query Genie
result = genie.query("What is the PA approval rate?")
print(result)

# Run test queries
genie.test_queries()
```

**Example Queries:**
- `"What is the overall PA approval rate?"`
- `"What is the average decision time?"`
- `"Show me the top 5 procedures by PA count"`
- `"How many PAs were auto-approved?"`

---

### **2. Knowledge Assistant Client**

```python
from mcp_tools_notebook_demo import KnowledgeAssistantClient

# Initialize
ka = KnowledgeAssistantClient()

# Query for clinical guidelines
guidelines = ka.query("What are the clinical guidelines for MRI knee?")

# Show results
if isinstance(guidelines, list):
    for result in guidelines:
        print(f"Content: {result['content']}")
        print(f"Source: {result['source']}\n")
```

**Example Queries:**
- `"What are the clinical guidelines for MRI knee procedures?"`
- `"What is the turnaround time for urgent PAs?"`
- `"What services do not require prior authorization?"`
- `"What is the appeal process for denied PAs?"`

---

### **3. UC Functions MCP Client**

```python
from mcp_tools_notebook_demo import UCFunctionsMCPClient

# Initialize
uc = UCFunctionsMCPClient()

# Look up member
member = uc.lookup_member("1001")
print(member)

# Look up provider
provider = uc.lookup_provider("PROV-123")
print(provider)

# Look up PA
pa = uc.lookup_pa("PA-001")
print(pa)
```

**Available Functions:**
- `lookup_member(member_id)` - Get member details
- `lookup_provider(provider_id)` - Get provider details
- `lookup_pa(pa_id)` - Get PA details

---

## 🏥 **Complete PA Processing Workflow**

### **Basic PA Processing**

```python
from mcp_tools_notebook_demo import PAProcessor

# Initialize processor (connects to all MCP tools)
processor = PAProcessor()

# Process a PA request
result = processor.process_pa_request(
    member_id="1001",
    provider_id="PROV-123",
    procedure_code="73721",  # MRI Knee
    clinical_notes="Patient presents with chronic knee pain for 4 months."
)

# Result contains:
# - member: Member information from UC Functions
# - provider: Provider information from UC Functions
# - guidelines: Clinical guidelines from Knowledge Assistant
# - analytics: Historical PA data from Genie
```

---

### **AI-Powered PA Decision**

```python
# Get AI-powered recommendation
decision = processor.make_ai_decision(
    member_id="1001",
    provider_id="PROV-123",
    procedure_code="73721",
    clinical_notes="Patient has documented knee pain for 4+ months, failed conservative therapy."
)

print(decision)
# Output: AI recommendation with reasoning (APPROVED/DENIED/PENDING)
```

---

### **Batch Processing**

```python
# Process multiple PA requests
pa_requests = [
    {
        "member_id": "1001",
        "provider_id": "PROV-123",
        "procedure_code": "73721",
        "notes": "Knee pain, 4+ months"
    },
    {
        "member_id": "1002",
        "provider_id": "PROV-456",
        "procedure_code": "93458",
        "notes": "Cardiac symptoms"
    },
    {
        "member_id": "1003",
        "provider_id": "PROV-789",
        "procedure_code": "27447",
        "notes": "Severe knee arthritis"
    }
]

# Process all requests
results = processor.batch_process(pa_requests)

# Results include status and decision for each PA
for result in results:
    print(f"Member {result['member_id']}: {result['status']}")
```

---

## ⚙️ **Configuration**

Update configuration in `mcp_tools_notebook_demo.py` or override in your notebook:

```python
from mcp_tools_notebook_demo import MCPConfig

# Update configuration
MCPConfig.CATALOG_NAME = "your_catalog"
MCPConfig.SCHEMA_NAME = "your_schema"
MCPConfig.GENIE_SPACE_ID = "your_genie_space_id"
MCPConfig.KNOWLEDGE_ASSISTANT_ENDPOINT_ID = "your_ka_endpoint"
MCPConfig.WORKSPACE_HOSTNAME = "your_workspace.azuredatabricks.net"
MCPConfig.AI_MODEL_NAME = "your_model_name"

# Print current config
MCPConfig.print_config()
```

---

## 📊 **Use Cases**

### **1. Automated PA Approval Pipeline**

```python
# Schedule this notebook to run daily
processor = PAProcessor()

# Get pending PAs from table
pending_pas = spark.sql("""
    SELECT member_id, provider_id, procedure_code, clinical_notes
    FROM prior_authorizations
    WHERE status = 'PENDING'
""").collect()

# Process each PA
for pa in pending_pas:
    decision = processor.make_ai_decision(
        member_id=pa.member_id,
        provider_id=pa.provider_id,
        procedure_code=pa.procedure_code,
        clinical_notes=pa.clinical_notes
    )
    
    # Update PA status based on decision
    # ...
```

---

### **2. PA Analytics Dashboard**

```python
genie = GenieMCPClient()

# Get key metrics
metrics = {
    "approval_rate": genie.query("What is the PA approval rate?"),
    "avg_decision_time": genie.query("What is the average decision time?"),
    "total_pas": genie.query("How many total PAs?"),
    "auto_approval_rate": genie.query("What percentage were auto-approved?")
}

# Display in dashboard
display(metrics)
```

---

### **3. Clinical Guidelines Search**

```python
ka = KnowledgeAssistantClient()

# Search for specific guidelines
procedures = ["73721", "93458", "27447", "45378"]

for procedure in procedures:
    guidelines = ka.query(f"Clinical guidelines for procedure {procedure}")
    print(f"\nProcedure {procedure}:")
    if isinstance(guidelines, list) and guidelines:
        print(guidelines[0]['content'][:300])
```

---

### **4. Member/Provider Lookup Service**

```python
uc = UCFunctionsMCPClient()

# Create lookup service
def get_pa_context(pa_id):
    """Get complete context for a PA"""
    
    # Get PA details
    pa = uc.lookup_pa(pa_id)
    
    # Get related member and provider
    member = uc.lookup_member(pa['member_id'])
    provider = uc.lookup_provider(pa['provider_id'])
    
    return {
        "pa": pa,
        "member": member,
        "provider": provider
    }

# Use it
context = get_pa_context("PA-001")
```

---

## 🎯 **Advanced Examples**

### **Custom Decision Logic**

```python
def custom_pa_decision(member_id, provider_id, procedure_code, clinical_notes):
    """Custom PA decision logic using MCP tools"""
    
    processor = PAProcessor()
    
    # Get all information
    member = processor.uc_functions.lookup_member(member_id)
    provider = processor.uc_functions.lookup_provider(provider_id)
    guidelines = processor.knowledge.query(f"Guidelines for {procedure_code}")
    analytics = processor.genie.query(f"Approval rate for {procedure_code}")
    
    # Apply custom business rules
    decision = "PENDING"
    reasons = []
    
    # Rule 1: Check member plan status
    if member.get('plan_status') != 'ACTIVE':
        decision = "DENIED"
        reasons.append("Member plan is not active")
        return decision, reasons
    
    # Rule 2: Check provider credentials
    if provider.get('status') != 'ACTIVE':
        decision = "DENIED"
        reasons.append("Provider is not active")
        return decision, reasons
    
    # Rule 3: Check clinical notes
    if len(clinical_notes) < 50:
        decision = "PENDING"
        reasons.append("Insufficient clinical documentation")
        return decision, reasons
    
    # Rule 4: Use AI for final decision
    ai_decision = processor.make_ai_decision(
        member_id, provider_id, procedure_code, clinical_notes
    )
    
    return ai_decision, reasons

# Use custom logic
decision, reasons = custom_pa_decision("1001", "PROV-123", "73721", "Patient has chronic knee pain...")
```

---

### **Integration with Delta Tables**

```python
# Save PA decisions to Delta table
from delta.tables import *

# Process PAs and save results
processor = PAProcessor()

pa_requests = spark.sql("SELECT * FROM pending_pas").collect()

results = []
for pa in pa_requests:
    decision = processor.make_ai_decision(
        member_id=pa.member_id,
        provider_id=pa.provider_id,
        procedure_code=pa.procedure_code,
        clinical_notes=pa.clinical_notes
    )
    
    results.append({
        "pa_id": pa.pa_id,
        "decision": decision,
        "processed_timestamp": datetime.now()
    })

# Save to Delta
results_df = spark.createDataFrame(results)
results_df.write.format("delta").mode("append").saveAsTable("pa_decisions")
```

---

## 🚀 **Scheduling and Automation**

### **Create a Databricks Workflow**

1. **Create notebook** using the MCP tools
2. **Schedule workflow** to run on a schedule (daily, hourly, etc.)
3. **Add alerts** for failures or specific conditions

```python
# Example: Daily PA processing job

# 1. Get pending PAs
pending_pas = spark.sql("""
    SELECT * FROM prior_authorizations 
    WHERE status = 'PENDING' 
    AND requested_date >= CURRENT_DATE - INTERVAL 1 DAY
""")

# 2. Process with MCP tools
processor = PAProcessor()
results = processor.batch_process(pending_pas.collect())

# 3. Update PA table with decisions
# ...

# 4. Send notifications for urgent cases
# ...
```

---

## 🐛 **Troubleshooting**

### **Common Issues**

**1. Authentication Errors**
```python
# Ensure you have proper workspace authentication
# In notebook, authentication is automatic
# For external scripts, set DATABRICKS_TOKEN or use profile

from databricks.sdk import WorkspaceClient
w = WorkspaceClient()  # Auto-detects credentials
```

**2. MCP URL Errors**
```python
# Double-check your MCP URLs
# Format: https://<workspace>/api/2.0/mcp/<type>/<id>

# Genie: /api/2.0/mcp/genie/<space_id>
# UC Functions: /api/2.0/mcp/functions/<catalog>/<schema>
```

**3. Tool Not Found**
```python
# List available tools to verify names
genie = GenieMCPClient()
genie.list_tools()

uc = UCFunctionsMCPClient()
uc.list_tools()
```

---

## 📚 **Additional Resources**

- **Streamlit App**: See `enhanced_healthcare_payor_app_mcp.py` for web UI implementation
- **Configuration**: See `config.py` for all settings
- **Documentation**: See `docs/` folder for detailed guides
- **Examples**: See `notebooks/` for more examples

---

## ✅ **Benefits of Using MCP Tools in Notebooks**

1. **Programmatic Access** - Call same tools as Streamlit app
2. **Batch Processing** - Process many PAs efficiently
3. **Scheduled Automation** - Run on schedule with Workflows
4. **Data Integration** - Combine with Spark/Delta for analytics
5. **Testing** - Test MCP tools and workflows
6. **Custom Logic** - Build custom decision pipelines
7. **Scalability** - Process thousands of PAs in parallel

---

## 🎉 **Getting Started**

```python
# 1. Quick test to verify everything works
quick_test_all()

# 2. Process a single PA
result = process_single_pa()

# 3. Get an AI decision
decision = get_ai_decision()

# 4. You're ready to build!
```

---

**Last Updated:** October 7, 2025  
**Author:** Healthcare AI System Team  
**Version:** 1.0



