# 📓 MCP Tools Demo Notebook - Quick Start

## 🎯 What This Notebook Does

An **interactive, cell-by-cell** tutorial for using MCP tools (Genie, Knowledge Assistant, UC Functions) in Databricks notebooks!

## 📦 What's Included

### **Part 1: Setup (Cells 1-6)**
- Install dependencies
- Import libraries  
- Configure workspace settings

### **Part 2: Genie MCP (Cells 7-17)**
- Initialize Genie client
- Run analytics queries
- **Try your own queries!** (Cell 17)

### **Part 3: Knowledge Assistant (Cells 18-24)**
- Query clinical guidelines
- Search PA policies
- **Try your own searches!** (Cell 24)

### **Part 4: UC Functions (Cells 25-37)**
- Initialize UC Functions client
- Look up members, providers, PAs
- **Try your own lookups!** (Cell 37)

### **Part 5: Real-World Examples (Cells 38-49)**
1. **Complete PA Context** - Get all info for a PA
2. **Analytics Dashboard** - Key metrics from Genie
3. **Batch Member Lookup** - Look up multiple members
4. **Guidelines Search** - Search multiple procedures
5. **AI-Powered Decision** - Full PA decision with LLM

---

## 🚀 How to Use

### **Quick Start:**

1. **Open the notebook** in Databricks
   ```
   notebooks/mcp_tools_demo.ipynb
   ```

2. **Update configuration** in Cell 6:
   - `GENIE_SPACE_ID`
   - `KNOWLEDGE_ASSISTANT_ENDPOINT_ID`  
   - `WORKSPACE_HOSTNAME`
   - Other settings

3. **Run cells in order** from top to bottom

4. **Try the interactive cells** marked with 🎯 YOUR TURN!

---

## 💡 Interactive "Try It Yourself" Cells

### **Cell 17: Try Your Own Genie Query**
```python
# 🎯 YOUR TURN: Edit the question below!
my_question = "How many PAs were auto-approved?"  # <-- EDIT THIS
```

### **Cell 24: Try Your Own Knowledge Assistant Query**
```python
# 🎯 YOUR TURN: Edit the question below!
my_question = "What is the appeal process for denied PAs?"  # <-- EDIT THIS
```

### **Cell 37: Try Your Own Lookup**
```python
# 🎯 YOUR TURN: Edit the IDs below!
lookup_type = "member"  # Choose: "member", "provider", or "pa"
lookup_id = "1002"      # <-- EDIT THIS
```

---

## 🎯 Example Queries to Try

### **Genie Analytics Queries:**
- `"What is the PA approval rate by provider?"`
- `"Show me PA trends over time"`
- `"Which procedure has the highest denial rate?"`
- `"What's the average cost per PA?"`

### **Knowledge Assistant Queries:**
- `"What are the guidelines for cardiac catheterization?"`
- `"What documentation is required for spinal fusion?"`
- `"When is retroactive PA review allowed?"`
- `"What defines medical necessity?"`

### **UC Functions Lookups:**
- Member IDs: `"1001"`, `"1002"`, `"1003"`, etc.
- Provider IDs: `"PROV-123"`, `"PROV-456"`, etc.
- PA IDs: `"PA-001"`, `"PA-002"`, etc.

---

## 🔧 Troubleshooting

### **Error: "Module not found: databricks_mcp"**
- Run Cell 1 to install dependencies
- Run Cell 2 to restart Python

### **Error: "Genie space not found"**
- Update `GENIE_SPACE_ID` in Cell 6
- Verify your Genie space exists

### **Error: "Knowledge Assistant endpoint not found"**
- Update `KNOWLEDGE_ASSISTANT_ENDPOINT_ID` in Cell 6
- Verify endpoint is deployed and ready

### **Error: "UC Functions not found"**
- Update `CATALOG_NAME` and `SCHEMA_NAME` in Cell 6
- Verify UC Functions exist with: `SHOW FUNCTIONS IN rtpa_catalog.payor_pa`

---

## 📊 What Each Section Teaches

| Section | What You Learn | Cells |
|---------|----------------|-------|
| **Setup** | Install packages, configure workspace | 1-6 |
| **Genie** | Natural language analytics queries | 7-17 |
| **Knowledge Assistant** | Search guidelines and policies | 18-24 |
| **UC Functions** | Look up members, providers, PAs | 25-37 |
| **Examples** | Real-world combined workflows | 38-49 |

---

## 🎓 Learning Path

### **Beginner:**
1. Run cells 1-37 in order
2. Try the "YOUR TURN" cells (17, 24, 37)
3. Understand what each tool does

### **Intermediate:**
1. Complete Beginner path
2. Run Examples 1-4 (cells 38-46)
3. Modify queries in examples

### **Advanced:**
1. Complete Intermediate path  
2. Run Example 5 (AI-Powered Decision, cells 47-48)
3. Create your own custom workflows
4. Build automation pipelines

---

## 🚀 Next Steps After Completing Notebook

1. **Build Custom Workflows**
   - Combine multiple examples
   - Create your own PA processing logic

2. **Schedule Automation**
   - Use Databricks Workflows
   - Run notebook on schedule (daily, hourly)

3. **Integrate with Data**
   - Read PAs from Delta tables
   - Write results back to tables
   - Build analytics dashboards

4. **Create Production Pipeline**
   - Batch process pending PAs
   - Auto-approve based on rules
   - Send notifications

---

## 📚 Additional Resources

- **Python Module**: `mcp_tools_notebook_demo.py` - Reusable functions
- **Guide**: `MCP_NOTEBOOK_GUIDE.md` - Detailed documentation
- **Streamlit App**: `enhanced_healthcare_payor_app_mcp.py` - Web UI version
- **Configuration**: `config.py` - All settings

---

## 🎉 Benefits of This Notebook

✅ **Interactive Learning** - Run code cell by cell  
✅ **Try It Yourself** - Edit queries and see results  
✅ **Real Examples** - Practical use cases included  
✅ **No Setup Required** - Everything in one notebook  
✅ **Production Ready** - Use code in real workflows  
✅ **Same Tools as App** - Identical to Streamlit app  

---

## ⭐ Key Features

- **49 Cells** - Complete tutorial
- **5 Parts** - Organized learning path
- **3 Interactive Cells** - Hands-on practice
- **5 Real Examples** - Production-ready workflows
- **All 3 MCP Tools** - Genie, KA, UC Functions

---

**Ready to learn? Open the notebook and start running cells!** 🚀

**File**: `notebooks/mcp_tools_demo.ipynb`



