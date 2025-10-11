# Master Prompt Quick Start Guide

## 🎯 What You Have

Two powerful documents:

1. **`PROJECT_REBUILD_PROMPT.md`** (600+ lines)
   - WHAT to build
   - Complete specifications
   - All requirements

2. **`HOW_TO_USE_MASTER_PROMPT.md`** (500+ lines)
   - HOW to use the prompt
   - Step-by-step workflows
   - Practical examples

## 🚀 Quick Start (5 Minutes)

### Scenario 1: "I want to rebuild this from scratch"

```bash
# Step 1: Open the master prompt
open docs/PROJECT_REBUILD_PROMPT.md

# Step 2: Choose your approach

OPTION A - Use AI Assistant:
1. Open Claude/ChatGPT/Cursor
2. Copy entire PROJECT_REBUILD_PROMPT.md
3. Paste and say: "Build this system following these specs"
4. Follow the 4-week implementation plan

OPTION B - Manual Implementation:
1. Follow "Implementation Priority Order" section
2. Start with Week 1: Foundation
3. Check off items as you complete
4. Validate against "Success Criteria"

OPTION C - Quick TL;DR:
1. Scroll to bottom of PROJECT_REBUILD_PROMPT.md
2. Use the condensed version
3. Good for prototypes
```

### Scenario 2: "I'm joining this project and need to understand it"

```bash
# Day 1: Read these sections in PROJECT_REBUILD_PROMPT.md
1. Project Overview
2. Architecture & Technology Stack  
3. Data Model

# Day 2: Set up and explore
cd /Users/vik.malhotra/hospital_ai_system
streamlit run enhanced_healthcare_payor_app_mcp.py

# Day 3: Read HOW_TO_USE_MASTER_PROMPT.md
Section: "Use Case 3: Onboarding New Developers"

# Day 4-5: Make first contribution
Pick a task from "Success Criteria" that's not checked
```

### Scenario 3: "I need to explain this to my boss"

```bash
# Open PROJECT_REBUILD_PROMPT.md

READ TOGETHER:
- Project Overview (business context)
- Real-World Use Cases (before/after examples)  
- Key Performance Targets (metrics)
- Success Criteria (deliverables)

DEMO:
- Show the Streamlit app
- Submit a test PA request
- Show <3 second decision
- Show complete audit trail
```

## 📋 The 3 Essential Workflows

### Workflow 1: Building a New Component

```
┌─────────────────────────────────────────────┐
│ 1. Find specification in                    │
│    PROJECT_REBUILD_PROMPT.md                │
└─────────────────┬───────────────────────────┘
                  ↓
┌─────────────────────────────────────────────┐
│ 2. Implement according to spec              │
│    (Use AI or code manually)                │
└─────────────────┬───────────────────────────┘
                  ↓
┌─────────────────────────────────────────────┐
│ 3. Write test based on spec                 │
└─────────────────┬───────────────────────────┘
                  ↓
┌─────────────────────────────────────────────┐
│ 4. Validate against success criteria        │
└─────────────────┬───────────────────────────┘
                  ↓
┌─────────────────────────────────────────────┐
│ 5. Check off ✅ in success criteria          │
└─────────────────────────────────────────────┘
```

### Workflow 2: Using with AI Assistant

```
┌─────────────────────────────────────────────┐
│ Open AI Assistant (Claude, ChatGPT, etc.)   │
└─────────────────┬───────────────────────────┘
                  ↓
┌─────────────────────────────────────────────┐
│ Paste PROJECT_REBUILD_PROMPT.md             │
│ or specific section                         │
└─────────────────┬───────────────────────────┘
                  ↓
┌─────────────────────────────────────────────┐
│ "Please implement [component]"              │
└─────────────────┬───────────────────────────┘
                  ↓
┌─────────────────────────────────────────────┐
│ AI generates code following spec            │
└─────────────────┬───────────────────────────┘
                  ↓
┌─────────────────────────────────────────────┐
│ Review, test, iterate                       │
└─────────────────┬───────────────────────────┘
                  ↓
┌─────────────────────────────────────────────┐
│ Validate: "Does this match the spec?"       │
└─────────────────────────────────────────────┘
```

### Workflow 3: Troubleshooting

```
┌─────────────────────────────────────────────┐
│ Something not working as expected?          │
└─────────────────┬───────────────────────────┘
                  ↓
┌─────────────────────────────────────────────┐
│ Find relevant section in                    │
│ PROJECT_REBUILD_PROMPT.md                   │
└─────────────────┬───────────────────────────┘
                  ↓
┌─────────────────────────────────────────────┐
│ Compare: Does implementation match spec?    │
└─────────────────┬───────────────────────────┘
                  ↓
        ┌─────────┴─────────┐
        ↓                   ↓
┌──────────────┐    ┌──────────────┐
│   MATCHES    │    │  DIFFERENT   │
└──────┬───────┘    └──────┬───────┘
       ↓                   ↓
┌──────────────┐    ┌──────────────┐
│ Issue is     │    │ Update code  │
│ elsewhere    │    │ to match     │
│              │    │ spec         │
└──────────────┘    └──────────────┘
```

## 🎯 Common Commands

### With AI Assistant (Cursor/VSCode)

```bash
# Reference prompt in code
@PROJECT_REBUILD_PROMPT.md implement UC function for eligibility

# Ask questions
@PROJECT_REBUILD_PROMPT.md how should emergency PAs be handled?

# Validate implementation  
@PROJECT_REBUILD_PROMPT.md does my code match section 6?
```

### With Claude/ChatGPT

```
[Paste PROJECT_REBUILD_PROMPT.md]

Then ask:
"Implement phase 1: Unity Catalog setup"
"Create the MCP client for UC Functions"
"Write tests for the PA decision logic"
"Does this match the specification?"
```

### For Documentation

```bash
# Quick search
grep -n "eligibility" docs/PROJECT_REBUILD_PROMPT.md
grep -n "Business Rules" docs/PROJECT_REBUILD_PROMPT.md
grep -n "Success Criteria" docs/PROJECT_REBUILD_PROMPT.md

# Find specific requirement
grep -A 10 "check_pa_eligibility" docs/PROJECT_REBUILD_PROMPT.md
```

## 📊 Progress Tracking

### Option 1: Checklist Approach

```bash
# Copy success criteria from PROJECT_REBUILD_PROMPT.md
# Create a tracking document

✅ COMPLETED:
- [x] Unity Catalog structure created
- [x] Sample data loaded
- [x] 8 UC Functions implemented
- [x] UC Functions tested

🚧 IN PROGRESS:
- [ ] MCP UC Functions client (50% done)
- [ ] MCP Genie client (25% done)

⏸️ NOT STARTED:
- [ ] MCP Knowledge Assistant client
- [ ] Agent orchestration
- [ ] Streamlit UI
```

### Option 2: Git Issues/Tickets

```bash
# Create 1 issue per major component
Issue #1: Implement 8 UC Functions [DONE]
Issue #2: MCP UC Functions Client [IN PROGRESS]
Issue #3: MCP Genie Client [TODO]
Issue #4: MCP Knowledge Assistant Client [TODO]
Issue #5: Agent Orchestration [TODO]
Issue #6: Streamlit Main App [TODO]
Issue #7: PA Submission Page [TODO]
Issue #8: PA Analytics Dashboard [TODO]
Issue #9: PA Lookup & Search [TODO]
Issue #10: Test Suite [TODO]
```

### Option 3: Phase Tracking

```bash
WEEK 1: FOUNDATION [✅ COMPLETE]
- Unity Catalog: ✅
- Sample Data: ✅
- UC Functions: ✅
- Testing: ✅

WEEK 2: MCP INTEGRATION [🚧 IN PROGRESS]
- UC Functions Client: ✅
- Genie Client: 🚧
- Knowledge Assistant: ⏸️
- Agent Setup: ⏸️

WEEK 3: UI & PA LOGIC [⏸️ NOT STARTED]
WEEK 4: POLISH & DEPLOY [⏸️ NOT STARTED]
```

## 💡 Pro Tips

### ✅ DO:

1. **Read the full prompt first** before coding
   - Understand the architecture
   - Know why decisions were made
   - See the big picture

2. **Keep both documents open**
   - PROJECT_REBUILD_PROMPT.md (WHAT)
   - Your code editor (WHERE)
   - HOW_TO_USE_MASTER_PROMPT.md (HOW)

3. **Use AI assistants effectively**
   - Give them the full prompt as context
   - Ask specific questions
   - Validate output against spec

4. **Check off completed items**
   - Satisfying ✅
   - Tracks progress
   - Shows what's left

5. **Follow the phases**
   - Build foundation first
   - Don't jump around
   - Each phase builds on previous

### ❌ DON'T:

1. **Skip reading** ("I'll figure it out")
   - You'll miss important details
   - Might build wrong thing

2. **Ignore architecture patterns**
   - Unity Catalog governance
   - MCP integration
   - Audit trails

3. **Deviate without reason**
   - Spec was carefully designed
   - Patterns are proven

4. **Forget to test**
   - Each component needs tests
   - Validate against spec

5. **Lose sight of business rules**
   - Emergency override
   - High-cost review
   - These are critical

## 🎓 Learning Path

### Beginner: Understanding the System

```
DAY 1: Read PROJECT_REBUILD_PROMPT.md sections 1-3
       Understand: What it is, why it exists, how it works

DAY 2: Run the existing system
       streamlit run enhanced_healthcare_payor_app_mcp.py
       
DAY 3: Read HOW_TO_USE_MASTER_PROMPT.md
       Understand: How to use these documents

DAY 4: Make a small change
       Add a test case, update UI text

DAY 5: Implement something new
       Add a new UC Function, following the pattern
```

### Intermediate: Building Components

```
WEEK 1: Implement one complete component
        Example: MCP client with tests

WEEK 2: Implement another component
        Example: UI page

WEEK 3: Integrate components
        Example: Connect UI to agent

WEEK 4: Add features
        Example: New analytics, new UC Function
```

### Advanced: Creating Variants

```
MONTH 1: Master the current system
         Build, test, deploy

MONTH 2: Adapt for new use case
         Claims processing, care coordination

MONTH 3: Architect new systems
         Use patterns from this project
```

## 🔗 Quick Links

| Need | Document | Section |
|------|----------|---------|
| **WHAT** to build | PROJECT_REBUILD_PROMPT.md | All sections |
| **HOW** to use prompt | HOW_TO_USE_MASTER_PROMPT.md | All sections |
| **Data model** | PROJECT_REBUILD_PROMPT.md | Section 2 |
| **UC Functions** | PROJECT_REBUILD_PROMPT.md | Section 3 |
| **MCP clients** | PROJECT_REBUILD_PROMPT.md | Section 4 |
| **UI specs** | PROJECT_REBUILD_PROMPT.md | Section 7 |
| **Business rules** | PROJECT_REBUILD_PROMPT.md | Section 6 |
| **Testing** | PROJECT_REBUILD_PROMPT.md | Section 10 |
| **Onboarding** | HOW_TO_USE_MASTER_PROMPT.md | Use Case 3 |
| **AI pairing** | HOW_TO_USE_MASTER_PROMPT.md | Use Case 2 |
| **Troubleshooting** | HOW_TO_USE_MASTER_PROMPT.md | Use Case 6 |

## 🎯 Success Checklist

Before you start:
- [ ] Read PROJECT_REBUILD_PROMPT.md completely
- [ ] Read HOW_TO_USE_MASTER_PROMPT.md overview
- [ ] Understand the 4-week implementation plan
- [ ] Set up your development environment

During development:
- [ ] Follow the phased approach
- [ ] Check off success criteria as you go
- [ ] Test each component against spec
- [ ] Maintain audit trails and governance

After completion:
- [ ] All success criteria checked ✅
- [ ] System performs per targets (<3s, >85% approval)
- [ ] Documentation complete
- [ ] Deployed and validated

## 🚀 Start Here

**Right now, do this:**

1. Open `docs/PROJECT_REBUILD_PROMPT.md`
2. Read the "Project Overview" section (top)
3. Read the "TL;DR" section (bottom)
4. Decide which use case applies to you
5. Go to `HOW_TO_USE_MASTER_PROMPT.md` and find that use case
6. Follow the steps!

---

**Remember**: These documents are your guide. Reference them constantly. They answer almost every question about "what to build" and "how to use the prompt."

Good luck! 🎉

