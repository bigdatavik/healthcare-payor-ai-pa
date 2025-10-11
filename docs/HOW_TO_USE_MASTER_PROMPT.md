# How to Use the Master Rebuild Prompt

## Overview

The `PROJECT_REBUILD_PROMPT.md` is a comprehensive specification that can be used in multiple ways. This guide shows you exactly HOW to use it in different scenarios.

## Use Case 1: Building from Scratch (Fresh Start)

### Scenario
You want to rebuild this project from zero, or create a similar system for a different use case.

### Steps

**Step 1: Read the Master Prompt**
```bash
# Open the master prompt document
open docs/PROJECT_REBUILD_PROMPT.md

# Or read it in your editor
code docs/PROJECT_REBUILD_PROMPT.md
```

**Step 2: Use with AI Assistant (e.g., Claude, ChatGPT, GitHub Copilot)**

```
METHOD A: Copy Entire Prompt
1. Open your AI assistant (Claude, ChatGPT, etc.)
2. Copy the ENTIRE contents of PROJECT_REBUILD_PROMPT.md
3. Paste into the chat
4. Add: "Please build this system following these specifications"
5. The AI will start implementing phase by phase

METHOD B: Copy Sections as Needed
1. Start with: "I need to build [specific component]"
2. Copy just that section from the prompt
3. Example: Copy "3. Unity Catalog Functions" section
4. Paste and ask: "Implement these UC Functions"
5. Iterate through sections

METHOD C: Use as Reference While Coding
1. Keep the prompt open in one window
2. Code in another window
3. Reference specifications as you build
4. Check off sections as you complete them
```

**Step 3: Follow Implementation Phases**

The prompt includes a 4-week plan. Follow it:

```bash
WEEK 1: Foundation
□ Create Unity Catalog (catalog, schema, tables)
□ Load sample data
□ Implement 8 UC Functions
□ Test functions directly
Deliverable: Working UC Functions with test data

WEEK 2: MCP Integration  
□ Implement mcp_uc_functions_client.py
□ Implement mcp_genie_client.py
□ Implement mcp_knowledge_assistant_client.py
□ Create LangChain tool wrappers
□ Build agent orchestration class
Deliverable: Working MCP clients + agent

WEEK 3: UI & PA Logic
□ Build main Streamlit app (enhanced_healthcare_payor_app_mcp.py)
□ Create PA submission page
□ Implement PA decision logic
□ Add analytics dashboard
Deliverable: Functioning UI with PA workflow

WEEK 4: Polish & Deploy
□ Add PA lookup & search
□ Complete test suite (test_pa_tools.py)
□ Write documentation
□ Deploy to Databricks
□ Conduct UAT
Deliverable: Production-ready system
```

**Step 4: Validate Against Success Criteria**

At the end, check the "Success Criteria" section:
```bash
□ All 8 UC Functions created and tested
□ All 3 MCP clients implemented
□ Agent orchestrates multi-tool queries
□ Streamlit UI provides complete PA workflow
□ Sample data loaded
□ Test suite passes
□ Documentation complete
□ Deployment successful
□ Audit trails working
□ HIPAA compliance validated
```

## Use Case 2: AI Pair Programming

### Scenario
You're using an AI coding assistant (Cursor, GitHub Copilot, etc.) and want it to help you build the system.

### Steps

**Step 1: Initial Context Setting**
```
In your AI chat:
"I'm building a Real-Time Prior Authorization system. I have a comprehensive 
specification. Let me share it with you."

[Paste PROJECT_REBUILD_PROMPT.md]

"Please confirm you understand the requirements."
```

**Step 2: Phase-by-Phase Development**

```
Example Interaction:

YOU: "Let's start with Phase 1: Foundation. Create the Unity Catalog structure 
      as specified in section 2."

AI: [Generates SQL for catalog/schema/tables]

YOU: "Now implement the 8 UC Functions from section 3."

AI: [Generates UC Function SQL]

YOU: "Test check_pa_eligibility function with member_id 1001"

AI: [Generates test code and executes]
```

**Step 3: Iterative Refinement**

```
YOU: "The eligibility function isn't handling null termination dates. 
      Check the specification and fix it."

AI: [References prompt, updates function]

YOU: "Now implement the MCP client for UC Functions per section 4."

AI: [Generates mcp_uc_functions_client.py]
```

**Step 4: Continuous Validation**

```
YOU: "Does our current implementation match the audit trail requirements 
      in section 9?"

AI: [Compares implementation to spec, suggests changes]
```

## Use Case 3: Onboarding New Developers

### Scenario
A new developer joins your team and needs to understand the system.

### Steps

**Day 1: System Overview**
```bash
READ THESE SECTIONS:
1. Project Overview
2. Core Requirements  
3. Architecture & Technology Stack
15. Success Criteria

ACTION:
- Read through without coding
- Ask questions about unclear parts
- Understand the "why" behind decisions
```

**Day 2: Data Layer**
```bash
READ:
2. Data Model
3. Unity Catalog Functions

ACTION:
- Set up local Databricks connection
- Run the UC setup notebook
- Query the tables directly
- Test each UC Function manually
```

**Day 3: Integration Layer**
```bash
READ:
4. MCP Client Implementation
5. AI Agent Architecture

ACTION:
- Review existing mcp_*_client.py files
- Understand tool wrapping pattern
- Run test_pa_tools.py
- See agent orchestration in action
```

**Day 4-5: Application Layer**
```bash
READ:
7. Streamlit UI Requirements
6. PA Decision Logic

ACTION:
- Run the Streamlit app locally
- Submit test PA requests
- Trace code flow from UI → Agent → UC Functions
- Understand business rules
```

**Week 2: Make First Contribution**
```bash
PICK A TASK:
- Add a new UC Function
- Enhance the UI
- Add test cases
- Improve documentation

VALIDATE:
- Does it match the specifications?
- Does it maintain the architecture patterns?
- Are audit trails preserved?
```

## Use Case 4: Creating a Variant (Different Use Case)

### Scenario
You want to adapt this for claims processing, care coordination, or another healthcare use case.

### Steps

**Step 1: Copy and Customize the Prompt**
```bash
# Make a copy
cp docs/PROJECT_REBUILD_PROMPT.md docs/CLAIMS_PROCESSING_PROMPT.md

# Edit key sections:
1. Change "Prior Authorization" → "Claims Processing"
2. Update data model (claims tables vs PA tables)
3. Modify UC Functions (adjudicate_claim vs check_pa_eligibility)
4. Adjust business rules (claims logic vs PA logic)
5. Update UI requirements (claims workflow vs PA workflow)
```

**Step 2: Keep Architecture Patterns**
```bash
KEEP THESE:
✓ Unity Catalog for governance
✓ MCP for tool integration
✓ Agent orchestration pattern
✓ Audit trail approach
✓ HIPAA compliance patterns
✓ Explainable AI design

CHANGE THESE:
✗ Specific table schemas
✗ UC Function names and logic
✗ Business rules
✗ UI workflow
✗ Sample data
```

**Step 3: Follow Same Implementation Phases**
```bash
The 4-week phased approach still applies:
Week 1: Data + Functions
Week 2: MCP Integration  
Week 3: UI + Logic
Week 4: Polish + Deploy
```

## Use Case 5: Explaining to Non-Technical Stakeholders

### Scenario
You need to explain the system to executives, clinical staff, or project managers.

### Steps

**Step 1: Use the Executive Summary**
```bash
READ TOGETHER:
- Project Overview (top section)
- Core Principles (section 1)
- Real-World Use Cases (examples)
- Business Impact metrics
- Success Criteria

SKIP:
- Technical implementation details
- Code examples
- Detailed specifications
```

**Step 2: Show the Flow**
```bash
WALK THROUGH:
"When a provider submits a PA request..."

1. It comes into our Streamlit UI
2. Our AI agent orchestrates multiple checks:
   - Eligibility verification (UC Function)
   - Clinical guideline matching (UC Function)  
   - Historical pattern analysis (Genie)
   - Policy document search (Knowledge Assistant)
3. Business rules determine the decision:
   - Emergency? → Immediate approval
   - High cost? → Route to reviewer
   - Clear match? → Auto-approve
4. Complete audit trail is created
5. Decision returned in <3 seconds
```

**Step 3: Address Concerns**
```bash
USE SECTION 9 for:
"How do we ensure HIPAA compliance?"
→ Point to governance section

"What if the AI makes a mistake?"  
→ Point to override mechanisms and human review

"Can we audit AI decisions?"
→ Point to audit trail examples
```

## Use Case 6: Debugging/Troubleshooting

### Scenario
The system isn't working as expected. Use the prompt to diagnose.

### Steps

**Step 1: Identify Which Component is Failing**
```bash
ERROR: UC Function returns wrong data
→ Check section 3 for correct function logic
→ Verify against specification
→ Test function in isolation

ERROR: Agent not calling correct tools  
→ Check section 5 for agent orchestration
→ Verify tool wrappers in section 4
→ Check LLM system prompt

ERROR: UI not displaying results
→ Check section 7 for UI requirements
→ Verify data format matches spec
→ Check error handling
```

**Step 2: Compare Against Specification**
```bash
# Use prompt as "source of truth"
QUESTION: "How should this behave?"
ANSWER: Find in prompt specification

EXAMPLE:
Q: Should emergency PAs be auto-approved?
A: Check section 6 - "Rule 1: EMERGENCY OVERRIDE"
   "If urgency == 'EMERGENCY' → AUTO-APPROVE"
```

**Step 3: Validate End-to-End**
```bash
# Use the test scenarios from prompt
Run each scenario from "Real-World Use Cases":
1. Routine office visit → Should auto-approve in ~3 seconds
2. High-cost surgery → Should route to review
3. Emergency procedure → Should immediate approve

If behavior differs, implementation doesn't match spec
```

## Quick Reference Commands

### For AI Assistants

**Cursor/VSCode with AI:**
```
@PROJECT_REBUILD_PROMPT.md implement the UC Functions for PA eligibility checking
```

**Claude/ChatGPT:**
```
[Paste prompt]
"Implement phase 1: Unity Catalog setup and UC Functions"
```

**GitHub Copilot:**
```
// Open PROJECT_REBUILD_PROMPT.md in one pane
// Start typing in code file
// Copilot suggests based on prompt context
```

### For Documentation

**Quick Lookup:**
```bash
# Find specific requirement
grep -n "check_pa_eligibility" docs/PROJECT_REBUILD_PROMPT.md

# Find business rules
grep -n "Rule 1:" docs/PROJECT_REBUILD_PROMPT.md

# Find success criteria
grep -n "Success Criteria" docs/PROJECT_REBUILD_PROMPT.md
```

### For Project Management

**Track Progress:**
```bash
# Copy success criteria into issues/tickets
1 ticket per UC Function
1 ticket per MCP client  
1 ticket per UI page
Use checkboxes from "Success Criteria" section
```

## Common Patterns

### Pattern 1: Component Development

```
For ANY component (UC Function, MCP client, UI page):

1. Find specification in prompt
2. Implement according to spec
3. Write test based on spec
4. Validate against success criteria
5. Document what you built
6. Check off in success criteria list
```

### Pattern 2: Architecture Validation

```
When making architecture decisions:

1. Check if prompt addresses it
2. If yes: Follow the pattern specified
3. If no: Choose option that aligns with:
   - Unity Catalog governance
   - MCP integration pattern
   - Audit trail requirements
   - HIPAA compliance
```

### Pattern 3: Problem Solving

```
When stuck:

1. Find relevant section in prompt
2. Read specification carefully
3. Check if implementation matches
4. Look at code examples
5. Verify test cases
6. Ask AI: "Does this match the spec in PROJECT_REBUILD_PROMPT.md?"
```

## Tips for Best Results

### ✅ DO:
- Read the entire prompt once before starting
- Follow the phased implementation plan
- Validate frequently against success criteria
- Use AI assistants with the prompt as context
- Keep the prompt open while coding
- Update the prompt if you discover better approaches

### ❌ DON'T:
- Skip reading sections ("I'll figure it out")
- Implement in random order
- Deviate from architecture without reason
- Ignore governance/compliance requirements
- Forget to test against specifications
- Lose sight of the business rules

## Measuring Success

### After Implementation, Ask:

**Functional:**
- ✅ Can I submit a PA and get a decision?
- ✅ Does it follow the business rules exactly?
- ✅ Are the use cases working as described?

**Technical:**
- ✅ Are all UC Functions implemented per spec?
- ✅ Do MCP clients work as specified?
- ✅ Does the agent orchestrate correctly?

**Governance:**
- ✅ Are audit trails complete?
- ✅ Is data lineage tracked?
- ✅ Are HIPAA controls in place?

**User Experience:**
- ✅ Is the UI intuitive per requirements?
- ✅ Are decisions explainable?
- ✅ Can reviewers override as specified?

## Getting Help

If you're unsure how to proceed:

1. **Re-read the prompt section** for that component
2. **Check the code examples** in the prompt
3. **Look at the success criteria** for that section
4. **Ask an AI assistant**: "Based on PROJECT_REBUILD_PROMPT.md, how should I implement [component]?"
5. **Compare with existing code** if rebuilding
6. **Ask on Databricks Community** with reference to the architecture

## Summary

The master prompt is:

✅ **A specification** - What to build
✅ **A guide** - How to build it  
✅ **A checklist** - How to validate
✅ **A teaching tool** - How to understand
✅ **A troubleshooting aid** - How to debug

**It's not meant to be read once and forgotten. It's a living document you reference throughout development.**

---

**Pro Tip**: Print out the "Success Criteria" section and check off items as you complete them. It's incredibly satisfying and keeps you on track! ✅

