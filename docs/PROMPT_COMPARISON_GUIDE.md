# Prompt Comparison Guide: Greenfield vs. Rebuild

## Overview

We now have TWO master prompts for different scenarios. This guide explains when to use which one.

## The Two Prompts

### 1. GREENFIELD_PROJECT_PROMPT.md
**"I'm starting from scratch with a business problem"**

### 2. PROJECT_REBUILD_PROMPT.md  
**"I have a working system and want to recreate it"**

## Quick Comparison

| Aspect | Greenfield Prompt | Rebuild Prompt |
|--------|------------------|----------------|
| **Starting Point** | Business problem only | Working system exists |
| **Purpose** | Design + Build | Recreate existing design |
| **Prescriptiveness** | Less (gives flexibility) | More (exact specifications) |
| **Length** | ~500 lines | ~600 lines |
| **Code Examples** | Minimal | Extensive |
| **Architecture** | Proposed by builder | Fully specified |
| **Flexibility** | High (solve how you want) | Low (match existing) |
| **Best For** | New projects, variants | Replication, documentation |

## When to Use GREENFIELD Prompt

### ✅ Use Greenfield If:

1. **Starting a New Project**
   - You have a business problem but no solution
   - You want AI/developer to design the architecture
   - You're exploring different approaches

2. **Creating a Variant**
   - Adapting for different healthcare use case (claims, care coordination)
   - Different industry (insurance, finance) with similar patterns
   - Want to maintain principles but change implementation

3. **Proof of Concept**
   - Quickly testing if AI can solve this problem
   - Want to see what's possible
   - Don't need exact replication

4. **Learning/Teaching**
   - Teaching AI/system design
   - Showing problem-solving process
   - Demonstrating architecture decisions

5. **Innovation Encouraged**
   - You want fresh ideas
   - Open to different technologies
   - Willing to explore alternatives

### Example Scenarios

**Scenario A: "Build me a claims processing system"**
→ Use GREENFIELD (new problem, similar pattern)

**Scenario B: "I want PA automation but for dental insurance"**
→ Use GREENFIELD (different domain, similar needs)

**Scenario C: "Build an AI system for supply chain optimization"**
→ Use GREENFIELD (different domain, but inspiration from PA patterns)

## When to Use REBUILD Prompt

### ✅ Use Rebuild If:

1. **Recreating Existing System**
   - You have working code and want to rebuild
   - Documentation purposes
   - Migration to new platform

2. **Onboarding Developers**
   - New team members need to understand existing system
   - Want them to follow established patterns
   - Need consistency with current architecture

3. **Creating Training Materials**
   - Building tutorials
   - Creating reference implementations
   - Educational content

4. **Exact Replication Needed**
   - Disaster recovery
   - Multi-region deployment
   - Creating development environments

5. **Quality Assurance**
   - Validating current implementation
   - Checking if system meets original specs
   - Compliance audits

### Example Scenarios

**Scenario A: "Rebuild this exact system in another Databricks workspace"**
→ Use REBUILD (exact replication)

**Scenario B: "New developer joining team, needs to understand our PA system"**
→ Use REBUILD (learn existing architecture)

**Scenario C: "Document our system for compliance audit"**
→ Use REBUILD (capture as-built specifications)

## Detailed Differences

### Greenfield Prompt Structure

```
1. The Problem (detailed business context)
   - Current pain points
   - Industry costs
   - Opportunity for improvement

2. What I Need You to Build (outcomes)
   - Primary goals
   - Key requirements
   - Success criteria

3. What I'm NOT Looking For (anti-patterns)

4. Example Use Cases (validation scenarios)

5. Design Principles (guiding philosophy)

6. Deliverables (phases and milestones)

7. Technical Guidance (OPTIONAL suggestions)

8. Questions to Answer (before starting)
```

**Philosophy:** "Here's the problem. Solve it well."

### Rebuild Prompt Structure

```
1. Project Overview (what exists)

2. Core Requirements (must-haves)

3. Data Model (exact schemas)
   - All tables with DDL
   - Sample data specs

4. Unity Catalog Functions (all 8 with SQL)

5. MCP Clients (all 3 with code)

6. Agent Architecture (exact implementation)

7. UI Requirements (pixel-perfect specs)

8. Business Rules (explicit code)

9. Configuration (complete config.py)

10. Testing Requirements (test suite)

11. Deployment (step-by-step)

12-15. Additional specs...
```

**Philosophy:** "Here's exactly what exists. Recreate it."

## Code Examples: Greenfield vs. Rebuild

### Greenfield (Conceptual)

```markdown
### Intelligent Decision Making

The system should:
- Verify patient eligibility automatically
- Match procedures against clinical guidelines
- Apply business rules (emergency override, high-cost review)
- Provide confidence scores with reasoning

**Decision categories:**
- Auto-Approve: Routine cases (target: 80-90%)
- Route to Review: Complex cases (10-20%)
- Emergency Override: Life-threatening (immediate)
```

**Note:** No code, describes what it should do

### Rebuild (Exact Specification)

```python
def process_pa_request(pa_data):
    """
    Main PA decision engine with explicit rules:
    
    Rule 1: EMERGENCY OVERRIDE
    if pa_data["urgency"] == "EMERGENCY":
        return {
            "decision": "APPROVED",
            "reasoning": "Emergency procedure - immediate approval",
            "processing_time": 2.1
        }
    
    Rule 2: HIGH-COST THRESHOLD
    if pa_data["estimated_cost"] > 20000:
        return {
            "decision": "PENDING_REVIEW",
            "reasoning": f"Cost ${pa_data['estimated_cost']} exceeds $20K threshold"
        }
    
    Rule 3: GUIDELINE MATCH + HIGH CONFIDENCE
    if guideline_match and confidence > 90:
        return {"decision": "APPROVED"}
    
    Rule 4: DEFAULT TO HUMAN REVIEW
    return {"decision": "PENDING_REVIEW"}
```

**Note:** Exact code with business logic

## Using Both Together

Sometimes you'll use BOTH prompts:

### Pattern: "Learn from existing, adapt for new"

```
Step 1: Study REBUILD prompt
        → Understand architecture patterns
        → See what works well
        → Learn design decisions

Step 2: Create variant from GREENFIELD
        → State your new problem
        → Reference patterns you learned
        → Give AI flexibility on implementation

Step 3: Blend approaches
        → Keep governance patterns (from REBUILD)
        → Keep architecture style (from REBUILD)  
        → Change domain logic (from GREENFIELD)
```

**Example:**

```
"I want to build a claims adjudication system. 

I've studied the PA system (PROJECT_REBUILD_PROMPT.md) and like:
- Unity Catalog governance approach
- MCP integration pattern
- Agent orchestration style
- Audit trail design

For claims adjudication, I need [describe claims-specific needs].

Please use similar architecture patterns but adapt for claims logic."
```

## Adaptation Guide

### From Greenfield → Rebuild

If you start with greenfield and build something successful:

```
1. Document what you built
2. Capture exact schemas, code, logic
3. Create a new "rebuild" prompt
4. Include all specifications
5. Now you can replicate it!
```

### From Rebuild → Greenfield

If you have rebuild prompt but want to create variant:

```
1. Extract principles (not implementations)
2. Identify patterns (not code)
3. Write greenfield prompt with:
   - Same problem category
   - Same design principles
   - Different domain specifics
4. Reference original for inspiration
```

## Choosing the Right Prompt: Decision Tree

```
START: Do you have an existing working system?
    │
    ├─ YES → Do you need exact replication?
    │   │
    │   ├─ YES → Use REBUILD
    │   │         (onboarding, documentation, migration)
    │   │
    │   └─ NO → Do you want same architecture patterns?
    │       │
    │       ├─ YES → Use BOTH
    │       │         (study rebuild, adapt in greenfield)
    │       │
    │       └─ NO → Use GREENFIELD
    │                (fresh approach, new design)
    │
    └─ NO → Do you have detailed requirements?
        │
        ├─ YES → Use GREENFIELD
        │         (problem understood, need solution)
        │
        └─ NO → Start even earlier!
                  (Problem definition phase)
```

## Real-World Examples

### Example 1: Startup Building PA Automation

**Situation:** Healthcare startup, no existing system, want to build PA automation

**Use:** GREENFIELD_PROJECT_PROMPT.md

**Why:** 
- Starting from zero
- Want AI to design architecture
- Open to best approaches
- Need to prove concept quickly

**Approach:**
```
1. Give GREENFIELD prompt to AI
2. AI proposes architecture
3. Review and refine
4. Build incrementally
5. Once working, create REBUILD prompt for documentation
```

### Example 2: Hospital System Expanding PA Tool

**Situation:** Have PA tool in production, want to deploy to 5 more hospitals

**Use:** PROJECT_REBUILD_PROMPT.md

**Why:**
- Working system exists
- Need exact replication
- Consistency across hospitals
- Proven architecture

**Approach:**
```
1. Use REBUILD prompt with AI
2. AI recreates exact system
3. Deploy to new environments
4. Validate against original
```

### Example 3: Insurance Company Building Claims System

**Situation:** Want claims adjudication, inspired by PA system architecture

**Use:** BOTH (study REBUILD, create from GREENFIELD)

**Why:**
- Different domain (claims vs. PA)
- Like the architecture patterns
- Need domain-specific logic
- Want proven governance approach

**Approach:**
```
1. Study PROJECT_REBUILD_PROMPT.md
   - Note Unity Catalog patterns
   - Note MCP integration
   - Note audit trail design

2. Create custom greenfield prompt:
   "Build claims adjudication system using:
   - Unity Catalog governance (like PA system)
   - MCP tool integration (like PA system)
   - But with claims-specific business logic:
     [describe claims rules]"

3. AI builds claims system with PA architecture patterns
```

### Example 4: Consulting Firm Template

**Situation:** Consulting firm wants template for client projects

**Use:** GREENFIELD (as template)

**Why:**
- Need flexible starting point
- Each client is different
- Want to show what's possible
- Not prescribing exact solution

**Approach:**
```
1. Customize GREENFIELD prompt per client
2. Keep problem statement generic
3. Let each implementation vary
4. Create REBUILD after each successful project
```

## Prompt Evolution

```
PROJECT LIFECYCLE:

Phase 1: Initial Problem
   → Use GREENFIELD
   → Design + Build
   
Phase 2: First Working Version
   → Document what you built
   → Success!
   
Phase 3: Want to Replicate
   → Create REBUILD prompt
   → Exact specifications
   
Phase 4: Want to Adapt
   → Study REBUILD patterns
   → Create new GREENFIELD for variant
   → Reuse good patterns
   
Phase 5: Mature Product Line
   → Multiple REBUILD prompts (one per variant)
   → GREENFIELD as template
   → Clear architecture principles
```

## Best Practices

### For Greenfield Projects

✅ **DO:**
- Be clear about the problem
- Define success metrics
- Give examples of good/bad outcomes
- Allow flexibility on HOW
- Focus on WHAT and WHY

❌ **DON'T:**
- Over-specify implementation
- Lock into specific technologies
- Include code (unless examples)
- Assume architecture
- Skip business context

### For Rebuild Projects

✅ **DO:**
- Include exact specifications
- Provide code examples
- Define all schemas
- Specify all business rules
- Include success criteria

❌ **DON'T:**
- Leave room for interpretation
- Skip technical details
- Assume "obvious" choices
- Forget edge cases
- Miss configuration details

## Summary

### Greenfield = Problem → Solution
- "Here's a problem. Design and build a solution."
- Starting point: Business need
- Outcome: New system

### Rebuild = Blueprint → Replication
- "Here's exactly what exists. Recreate it."
- Starting point: Working system
- Outcome: Identical copy

### Both Together = Inspiration → Adaptation
- "Learn from this. Build something similar."
- Starting point: Proven patterns
- Outcome: Variant system

## Quick Reference

| If You Need... | Use This |
|----------------|----------|
| Build something new | GREENFIELD |
| Copy existing system | REBUILD |
| Teach AI design | GREENFIELD |
| Onboard developers | REBUILD |
| Prove a concept | GREENFIELD |
| Deploy to new region | REBUILD |
| Create variant | BOTH (study, adapt) |
| Document as-built | REBUILD |
| Explore alternatives | GREENFIELD |
| Maintain consistency | REBUILD |

---

**Location of Prompts:**
- Greenfield: `docs/GREENFIELD_PROJECT_PROMPT.md`
- Rebuild: `docs/PROJECT_REBUILD_PROMPT.md`
- Usage Guide: `docs/HOW_TO_USE_MASTER_PROMPT.md`
- Quick Start: `docs/MASTER_PROMPT_QUICK_START.md`

**Choose wisely, build boldly!** 🚀

