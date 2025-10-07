# 💬 Chat Assistant Page - Quick Start Guide

**Page:** First page of the Healthcare Payor AI System  
**Purpose:** Main interface for interacting with all MCP tools (Genie, UC Functions, Knowledge Assistant)

---

## 🎯 **What This Page Does**

The Chat Assistant is your **AI-powered interface** that can:
- ✅ Answer questions using Knowledge Assistant (PA policies, guidelines)
- ✅ Query data using Genie (analytics, trends, reports)
- ✅ Execute UC Functions (check eligibility, get guidelines, find similar cases)
- ✅ Combine all three tools to give comprehensive answers

---

## 🚀 **Quick Test Queries (Try These Now!)**

### **Test 1: Knowledge Assistant** 📚
**Works:** ✅ Right now (if KA is configured)

```
What are the clinical guidelines for MRI knee procedures?
```

**Expected Answer:**
- Returns MRI knee criteria
- Requires 3+ months documented pain
- Failed conservative treatment
- Clinical exam findings

---

### **Test 2: PA Policies** 📋
**Works:** ✅ Right now

```
What's the turnaround time for urgent prior authorizations?
```

**Expected Answer:**
- Standard: 72 hours
- Urgent: 24 hours
- Emergency: 1 hour

---

### **Test 3: Services Not Requiring PA** 🏥
**Works:** ✅ Right now

```
What services don't require prior authorization?
```

**Expected Answer:**
- Emergency care
- Preventive services
- Primary care visits
- Generic medications

---

### **Test 4: Genie Data Query** 📊
**Works:** ⏳ After adding `payor_pa` schema to Genie

```
How many PA records are in the system?
```

**Expected Answer:**
- "There are 50 PA records in the prior_authorizations table"

---

### **Test 5: UC Function Call** 🔧
**Works:** ⏳ After running RTPA notebook

```
Check eligibility for member 1001
```

**Expected Answer:**
- Member: John Doe
- Plan: PPO-Gold
- Status: ACTIVE
- Effective Date: 2024-01-01

---

## 📚 **Example Conversations**

### **Conversation 1: Understanding PA Requirements**

**You:** "What are the requirements for approving a cardiac catheterization?"

**AI Agent:**
1. Calls Knowledge Assistant for cardiac guidelines
2. Returns:
   - Clinical indications (chest pain, abnormal stress test, etc.)
   - Required documentation (cardiac history, prior testing)
   - Exclusion criteria
   - Special considerations

---

### **Conversation 2: Data Analysis**

**You:** "Show me PA approval rates by procedure type"

**AI Agent:**
1. Calls Genie to query `prior_authorizations` table
2. Groups by `procedure_code`
3. Calculates approval rates
4. Returns table or chart with results

---

### **Conversation 3: Member Lookup**

**You:** "Is member 1001 eligible for services on October 15, 2024?"

**AI Agent:**
1. Calls UC Function `check_pa_eligibility(1001, 2024-10-15)`
2. Returns eligibility status with plan details

---

### **Conversation 4: Complex Query (Multi-Tool)**

**You:** "Show me PA approval rates for MRI procedures and explain the clinical guidelines"

**AI Agent:**
1. Calls Genie: Queries approval rates for MRI procedures
2. Calls Knowledge Assistant: Retrieves MRI clinical guidelines
3. Combines both: 
   - "MRI procedures have an 85% approval rate"
   - "Guidelines require 3+ months pain, failed conservative treatment..."
   - "Most denials are due to insufficient documentation"

---

## 🎓 **Learning Path: Start Here**

### **Step 1: Test Knowledge Assistant (5 min)**

Try these 5 queries:
1. "What are PA turnaround times?"
2. "What services require prior authorization?"
3. "Explain medical necessity criteria"
4. "What's the appeal process for denied PAs?"
5. "What are the guidelines for spinal fusion surgery?"

**Goal:** Understand how Knowledge Assistant retrieves policy information

---

### **Step 2: Test Genie (5 min)**

**Prerequisites:** 
- ✅ RTPA notebook run in Databricks
- ✅ `payor_pa` schema added to Genie space

Try these 5 queries:
1. "How many PAs are in the system?"
2. "Show me PA approval rates"
3. "What's the average decision time?"
4. "Which providers submit the most PAs?"
5. "Show me denied PAs with reasons"

**Goal:** Understand how Genie queries structured data

---

### **Step 3: Test UC Functions (5 min)**

**Prerequisites:** 
- ✅ RTPA notebook run in Databricks

Try these 5 queries:
1. "Check eligibility for member 1001"
2. "Get clinical guidelines for procedure 73721"
3. "Find similar PA cases for MRI procedures"
4. "Show PA analytics for the last 30 days"
5. "Submit a PA request for member 1001 and procedure 73721"

**Goal:** Understand how UC Functions execute business logic

---

### **Step 4: Complex Queries (10 min)**

Combine multiple tools:

1. **Analysis + Guidelines:**
   ```
   "Show me approval rates for cardiac procedures and explain the guidelines"
   ```

2. **Member History + Analytics:**
   ```
   "Show me all PAs for member 1001 and compare to average approval rates"
   ```

3. **Provider Performance + Guidelines:**
   ```
   "Which providers have the highest approval rates for orthopedic procedures?"
   ```

4. **Trend Analysis:**
   ```
   "Show PA volume trends over the last 3 months and identify any patterns"
   ```

5. **Decision Support:**
   ```
   "Should I approve a PA for MRI knee for a patient with 2 months of pain?"
   ```

**Goal:** See how the AI agent orchestrates multiple tools

---

## 💡 **Pro Tips**

### **1. Be Specific**
✅ Good: "What are the clinical guidelines for MRI knee (CPT 73721)?"  
❌ Vague: "Tell me about MRI"

### **2. Ask Follow-Up Questions**
```
You: "Show me PA approval rates"
AI: [Returns data]
You: "Now show me just the denied PAs"
AI: [Filters to denials]
You: "What are the top 3 denial reasons?"
AI: [Analyzes denial reasons]
```

### **3. Request Specific Formats**
```
"Show me PA approval rates as a table"
"Give me PA analytics as a chart"
"Summarize the guidelines in bullet points"
```

### **4. Combine Data with Context**
```
"Show me denied PAs and explain why they might have been denied based on guidelines"
```

### **5. Ask for Explanations**
```
"Why was PA-001 denied?"
"What documentation is missing for this PA?"
"How can I improve approval rates?"
```

---

## 🔍 **What's Happening Behind the Scenes**

When you ask a question, the AI agent:

1. **Analyzes your query** - Determines intent and required tools
2. **Routes to appropriate tool(s)**:
   - Knowledge Assistant → Policy/guideline questions
   - Genie → Data queries, analytics, trends
   - UC Functions → Business logic, calculations, lookups
3. **Executes tool calls** - May call multiple tools in sequence
4. **Synthesizes response** - Combines results into coherent answer
5. **Returns answer** - With citations and sources

---

## 📊 **What Each Tool Does**

### **Knowledge Assistant** 📚
- **Purpose:** Answer questions about policies, guidelines, procedures
- **Data Source:** Text documents (PA guidelines, policies)
- **Best For:** "What", "How", "Why" questions about rules
- **Examples:**
  - "What are the PA requirements?"
  - "How do I appeal a denial?"
  - "Why is documentation important?"

---

### **Genie** 📊
- **Purpose:** Query and analyze structured data
- **Data Source:** Unity Catalog tables (prior_authorizations, etc.)
- **Best For:** Analytics, trends, reports, data exploration
- **Examples:**
  - "How many PAs were submitted?"
  - "Show me approval rates by provider"
  - "What's the average decision time?"

---

### **UC Functions** 🔧
- **Purpose:** Execute business logic and calculations
- **Data Source:** Unity Catalog functions (custom Python/SQL)
- **Best For:** Lookups, validations, calculations, submissions
- **Examples:**
  - "Check member eligibility"
  - "Get clinical guidelines for a procedure"
  - "Find similar PA cases"

---

## 🎯 **Common Use Cases**

### **Use Case 1: PA Submission Review**

**Scenario:** Provider submits PA, you need to review

**Queries:**
1. "Check eligibility for member 1001"
2. "Get clinical guidelines for procedure 73721"
3. "Find similar PA cases for MRI knee"
4. "What's the typical approval rate for this procedure?"

**Result:** Complete context to make informed decision

---

### **Use Case 2: Performance Monitoring**

**Scenario:** Weekly PA operations review

**Queries:**
1. "Show me PA volume for the last week"
2. "What's the approval rate this week vs last week?"
3. "Which procedures had the most denials?"
4. "What's the average decision time?"

**Result:** Comprehensive performance dashboard

---

### **Use Case 3: Provider Support**

**Scenario:** Provider calls asking about PA requirements

**Queries:**
1. "What are the requirements for cardiac catheterization?"
2. "What documentation is needed?"
3. "What's the typical turnaround time?"
4. "How do I appeal if denied?"

**Result:** Complete provider guidance

---

### **Use Case 4: Compliance Audit**

**Scenario:** Reviewing PA decisions for compliance

**Queries:**
1. "Show me all PAs decided in the last month"
2. "Which PAs were denied and why?"
3. "Are we meeting turnaround time requirements?"
4. "Show me PAs that don't follow clinical guidelines"

**Result:** Audit-ready compliance report

---

## 🚨 **Troubleshooting**

### **Issue: "I don't have access to that information"**

**Cause:** Tool not configured or data doesn't exist

**Solutions:**
1. Check if RTPA notebook has been run
2. Verify Genie space has `payor_pa` schema
3. Confirm Knowledge Assistant is indexed
4. Try a different query to test each tool separately

---

### **Issue: Slow responses**

**Cause:** Complex queries or large datasets

**Solutions:**
1. Add date filters: "Show PAs from last 30 days"
2. Limit results: "Show top 10 providers"
3. Be more specific: "Show denied PAs only"

---

### **Issue: Incorrect answers**

**Cause:** Ambiguous query or missing context

**Solutions:**
1. Be more specific with procedure codes, dates, member IDs
2. Ask follow-up questions to clarify
3. Request sources: "Show me where this information comes from"

---

## 📚 **Next Steps**

### **After Testing Chat Assistant:**

1. ✅ Navigate to **"🏥 Prior Authorization"** page
   - Submit PA requests
   - View analytics dashboard
   - Review clinical guidelines
   - See recent decisions

2. ✅ Navigate to **"📊 Analytics"** page (if available)
   - View pre-built dashboards
   - Explore trends and patterns
   - Export reports

3. ✅ Run the RTPA notebook in Databricks
   - Enables full UC Functions
   - Populates data for Genie queries
   - Creates Knowledge Assistant content

---

## 🎓 **Training Exercises**

### **Exercise 1: Policy Expert (10 min)**

Ask 10 questions about PA policies and guidelines. Goal: Become familiar with all policy areas.

### **Exercise 2: Data Analyst (10 min)**

Ask 10 analytical questions about PA data. Goal: Understand data structure and metrics.

### **Exercise 3: Decision Support (10 min)**

Ask 5 complex questions that require multiple tools. Goal: See how agent orchestrates tools.

### **Exercise 4: Provider Support (10 min)**

Role-play: You're helping a provider. Ask questions they would ask. Goal: Practice real-world scenarios.

---

## 📞 **Need Help?**

**Common Questions:**
- "What can you help me with?" → Lists capabilities
- "Show me example queries" → Provides sample questions
- "How do I check PA eligibility?" → Explains process
- "What tools do you have access to?" → Lists MCP tools

---

**Last Updated:** October 5, 2025  
**System:** Healthcare Payor AI with MCP Integration  
**Tools:** Genie, UC Functions, Knowledge Assistant

