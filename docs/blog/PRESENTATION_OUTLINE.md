# Presentation Outline: Simplifying Healthcare AI with Multiagent Orchestration

## Conference Talk / Technical Meetup

**Duration:** 30-45 minutes (30 min presentation + 15 min Q&A)  
**Audience:** Data engineers, ML engineers, healthcare tech professionals  
**Level:** Intermediate

---

## Slide Deck Structure (20-25 slides)

### SLIDE 1: Title Slide
**Content:**
```
From 3 MCP Clients to 1 Unified Orchestrator:
Simplifying Healthcare AI

[Your Name]
[Your Title/Company]
[Date]

GitHub: bigdatavik/healthcare-payor-ai-pa
Branch: pa-mas
```

**Speaker Notes:**
- Introduce yourself (30 seconds)
- Set context: This is a follow-up to previous work on PA systems
- Mention this is a real production system, not a demo

---

### SLIDE 2: The Prior Authorization Problem
**Content:**
```
The Challenge: Prior Authorization in Healthcare

• 3-5 days manual processing
• $40-50 cost per PA
• High denial rates
• Administrative burden on providers
• Delays patient care

Our Goal: AI-powered automation in <30 seconds
```

**Visual:** Before/after comparison chart

**Speaker Notes:**
- Quickly recap the healthcare problem (1 minute)
- Reference previous blog post/presentation for those who want details
- Set up why this matters

---

### SLIDE 3: Our Initial Solution
**Content:**
```
Built with Databricks MCP

✅ Genie (Analytics)
✅ UC Functions (8 serverless functions)
✅ Knowledge Assistant (Policy/guideline search)

Result: <30 sec processing, 85% auto-approval rate
```

**Visual:** Simple architecture diagram showing 3 separate boxes

**Speaker Notes:**
- This worked great as a proof-of-concept
- Got excellent results
- But... (transition to next slide)

---

### SLIDE 4: But We Had a Problem...
**Content:**
```
Managing 3 Separate Clients Was Complex

❌ 5 configuration variables
❌ 40+ lines of authentication code
❌ Manual tool selection logic
❌ 11 tests to maintain
❌ Cloud deployment BROKEN

"It works on my machine" 😅
```

**Visual:** Tangled spaghetti architecture or confused developer meme

**Speaker Notes:**
- Worked great locally
- Completely broke in Databricks Apps
- Authentication was a nightmare
- Time to simplify

---

### SLIDE 5: Architecture Complexity (Before)
**Content:**
```python
# Before: Manual orchestration
from mcp_genie_client import get_genie_client
from mcp_uc_functions_client import get_uc_functions_client
from mcp_knowledge_assistant_client import get_knowledge_assistant_client

genie = get_genie_client()
uc_functions = get_uc_functions_client()
knowledge = get_knowledge_assistant_client()

# Manually decide which tool to use
if query_type == "analytics":
    result = genie.query(...)
elif query_type == "data":
    result = uc_functions.call(...)
```

**Speaker Notes:**
- Walk through the code (1-2 minutes)
- Emphasize the manual decision logic
- Mention this gets worse with error handling, retries, etc.

---

### SLIDE 6: The Solution: Databricks MAS
**Content:**
```
Multiagent Orchestrator (MAS)

A unified endpoint that:
✅ Automatically routes queries
✅ Coordinates multiple tools
✅ Uses natural language
✅ Handles authentication
✅ Works everywhere

Single endpoint. Natural language. Magic! ✨
```

**Visual:** Clean, simple architecture diagram with MAS in the center

**Speaker Notes:**
- Introduce MAS
- Explain what it does
- Set up the transformation

---

### SLIDE 7: Simplified Architecture (After)
**Content:**
```python
# After: Single unified orchestrator
from mcp_mas_client import get_mas_client

mas = get_mas_client()

# Natural language - MAS routes automatically
result = mas.query_mas("What is the current PA approval rate?")
result = mas.query_mas("Check eligibility for member 1001")
result = mas.query_mas("Get clinical guideline for procedure 73721")
```

**Visual:** Side-by-side with previous slide

**Speaker Notes:**
- Show how much simpler the code is
- Emphasize natural language interface
- No more manual routing

---

### SLIDE 8: Real PA Workflow (Before)
**Content:**
```python
def process_pa_request(member_id, procedure_code):
    # Step 1: UC Functions
    eligibility = uc_functions.check_pa_eligibility(member_id, date)
    if not eligibility['is_eligible']:
        return {"status": "DENIED"}
    
    # Step 2: Knowledge Assistant
    guidelines = knowledge.query(f"guidelines for {procedure_code}")
    
    # Step 3: Genie
    similar = genie.query(f"similar cases for {procedure_code}")
    
    # Step 4: UC Functions again
    pa_id = uc_functions.submit_pa_request(member_id, procedure_code)
    
    # Manual orchestration logic...
    return {"status": "APPROVED", "pa_id": pa_id, ...}
```

**Speaker Notes:**
- Real production code (simplified)
- 30+ lines of orchestration
- Multiple client calls
- Error handling not shown (makes it even longer)

---

### SLIDE 9: Real PA Workflow (After)
**Content:**
```python
def process_pa_request(member_id, procedure_code):
    # Single natural language query
    result = mas.query_mas(
        f"Process PA request for member {member_id}, "
        f"procedure {procedure_code}. "
        f"Check eligibility, get guidelines, and find similar cases."
    )
    return result  # MAS coordinated all 3 tools!
```

**Visual:** Show dramatic reduction with arrow pointing to code reduction %

**Speaker Notes:**
- Same functionality
- 30+ lines → 5 lines
- MAS handles orchestration
- Error handling built-in

---

### SLIDE 10: The Authentication Nightmare
**Content:**
```
Why Cloud Deployment Failed

Local Dev: ✅ PAT tokens in ~/.databrickscfg
Cloud (Databricks Apps): ❌ OAuth/managed identity

Our mistake: Trying to extract tokens manually

def _get_databricks_token(self):
    # 40+ lines of token extraction...
    # Doesn't work in cloud! 
```

**Visual:** Sad cloud emoji or broken pipeline

**Speaker Notes:**
- This is where we spent most time debugging
- Token extraction approach fundamentally wrong
- Different auth models in different environments

---

### SLIDE 11: The Authentication Breakthrough
**Content:**
```python
# Before: Manual token extraction (40+ lines)
def _get_databricks_token(self):
    if os.environ.get('DATABRICKS_TOKEN'):
        return os.environ.get('DATABRICKS_TOKEN')
    # ... 35 more lines

# After: Databricks SDK built-in (5 lines)
def _initialize_openai_client(self):
    self.openai_client = self.workspace_client \
        .serving_endpoints \
        .get_open_ai_client()
```

**Visual:** Highlight the SDK method call

**Speaker Notes:**
- Single SDK method handles everything
- Works in all environments
- 87% code reduction
- This was the key to cloud deployment

---

### SLIDE 12: Why This Works
**Content:**
```
Databricks SDK Handles Auth Automatically

✅ Local: Uses ~/.databrickscfg (PAT)
✅ Cloud: Uses OAuth/managed identity
✅ Notebooks: Uses execution context
✅ CI/CD: Uses service principal

No environment-specific code needed!
```

**Speaker Notes:**
- Platform does the heavy lifting
- One code path for all environments
- Lesson: Use platform capabilities

---

### SLIDE 13: The Impact - Metrics
**Content:**
```
Before vs After

Configuration:     5 vars → 2 vars (60% ↓)
Client Files:      3 files → 1 file (67% ↓)
Auth Code:         40 lines → 5 lines (87% ↓)
Test Count:        11 tests → 9 tests
Setup Time:        30 min → 15 min (50% ↓)
Cloud Deployment:  ❌ → ✅ Production-ready
```

**Visual:** Bar chart or infographic showing improvements

**Speaker Notes:**
- Quantify the benefits (30 seconds)
- Not just simpler, but more reliable
- Cloud-ready was the big win

---

### SLIDE 14: Test Results
**Content:**
```bash
$ python tests/test_production_readiness.py

🧪 PRODUCTION READINESS TEST SUITE (MAS)
=========================================

✅ Workspace Connection
✅ MAS Endpoint Connection  
✅ MAS Data Queries
✅ MAS Policy Queries
✅ MAS Analytics Queries
✅ PA Scenarios (4 tests)

Total Tests: 9
✅ Passed: 9
❌ Failed: 0
📈 Pass Rate: 100.0%

🎉 PRODUCTION READY!
```

**Speaker Notes:**
- All tests passing
- Simpler test suite
- Production confidence

---

### SLIDE 15: [DEMO] Live Demo or Video
**Content:**
```
DEMO: MAS in Action

1. Show natural language query
2. MAS routes to appropriate tool
3. Multiple tools coordinated
4. Results returned
```

**Demo Options:**
- Live: Run test suite (2 min)
- Live: Show Streamlit app with MAS queries (3 min)
- Video: Pre-recorded demo (2 min)

**Speaker Notes:**
- This is the fun part
- Show the natural language interface
- Highlight automatic routing
- HAVE A BACKUP VIDEO IN CASE LIVE FAILS

---

### SLIDE 16: Lessons Learned #1
**Content:**
```
What Worked Well

✅ Incremental Migration
   → Kept old clients while building MAS
   
✅ Test-Driven Refactoring
   → Updated tests first
   
✅ Documentation Alongside Code
   → Living docs helped team

✅ Cloud-First Thinking
   → Used platform methods, not custom code
```

**Speaker Notes:**
- Share process, not just outcome
- Incremental reduced risk
- Tests gave confidence

---

### SLIDE 17: Lessons Learned #2
**Content:**
```
Gotchas We Hit (So You Don't Have To)

❌ Manual token extraction doesn't work in cloud
   ✅ Use workspace_client.serving_endpoints.get_open_ai_client()

❌ OpenAI SDK has 2 APIs (chat vs responses)
   ✅ MAS uses responses.create(), not chat.completions.create()

❌ Import errors in test environments
   ✅ Made Streamlit optional with try/except
```

**Visual:** Before/after or X → ✓ format

**Speaker Notes:**
- These cost us days of debugging
- Save your audience the pain
- Specifics matter

---

### SLIDE 18: Architecture Evolution Journey
**Content:**
```
Our Journey

Week 1: Create MAS client
Week 2: Update main app & PA page
Week 3: Refactor tests, fix cloud auth
Week 4: Update docs, delete old clients
Week 5: Deploy to Databricks Apps

Total: 1 month, 2 engineers
```

**Visual:** Timeline or roadmap graphic

**Speaker Notes:**
- Realistic timeline
- Small team
- Incremental approach worked

---

### SLIDE 19: What's Next
**Content:**
```
Future Enhancements

🔮 More specialized agents
   → Claims processing
   → Provider network optimization
   
🔮 Enhanced orchestration
   → Conversation memory across sessions
   → Custom routing logic
   
🔮 Additional integrations
   → Databricks SQL
   → MLflow models
```

**Speaker Notes:**
- This is just the beginning
- Platform enables more
- Open to ideas/collaboration

---

### SLIDE 20: Key Takeaways
**Content:**
```
3 Big Lessons

1️⃣ Simplify Before You Scale
   → Unified architectures are easier to maintain

2️⃣ Leverage Platform Capabilities  
   → SDK auth saved 87% of code

3️⃣ Natural Language > Direct APIs
   → Better developer experience
```

**Speaker Notes:**
- Recap main points (1 minute)
- Make them actionable
- Relate to audience's work

---

### SLIDE 21: Try It Yourself
**Content:**
```
Open Source & Production-Ready

GitHub: bigdatavik/healthcare-payor-ai-pa
Branch: pa-mas
Tests: 9/9 passing ✅
Setup Time: 15-20 minutes

Blog Post: [URL]
Documentation: docs/
Code: mcp_mas_client.py
```

**Visual:** QR code to GitHub repo

**Speaker Notes:**
- Encourage hands-on exploration
- Everything is documented
- Open to contributions

---

### SLIDE 22: Q&A
**Content:**
```
Questions?

Find me:
🐙 GitHub: bigdatavik
💼 LinkedIn: [Your LinkedIn]
🐦 Twitter: [Your Twitter]
✉️  Email: [Your Email]

Thank you! 🙏
```

**Speaker Notes:**
- Open floor to questions
- Mention you'll stick around after
- Thank organizers/audience

---

## Alternative: Lightning Talk Version (10 minutes)

### Condensed Slide Deck (10 slides)

1. **Title Slide** (30 sec)
2. **The Problem** - 3 clients, complex (1 min)
3. **The Solution** - MAS orchestrator (1 min)
4. **Code Comparison** - Before/after (2 min)
5. **The Authentication Fix** - Key insight (2 min)
6. **The Results** - Metrics (1 min)
7. **Key Lesson** - Simplify before scale (1 min)
8. **Try It Yourself** - GitHub + QR code (1 min)
9. **Q&A** (remaining time)

---

## Workshop Version (2 hours)

### Extended Format with Hands-On

**Part 1: Presentation** (45 min)
- Full slide deck above
- More time for Q&A

**Part 2: Live Coding** (30 min)
- Set up MAS client from scratch
- Show authentication setup
- Create simple query examples

**Part 3: Hands-On Lab** (45 min)
- Participants clone the repo
- Run tests locally
- Modify queries
- Observe MAS routing

**Materials Needed:**
- GitHub repo access
- Databricks workspace (or free trial)
- Python 3.11+ environment
- Sample data (provided in repo)

---

## Presentation for Business Audiences (15-20 minutes)

### Executive/Leadership Version (10-12 slides)

**Focus:** ROI, risk reduction, time to market

1. **Title Slide**
2. **Business Problem** - PA costs, delays
3. **Our Solution** - AI automation
4. **The Challenge** - Complexity at scale
5. **The Simplification** - 60% reduction
6. **ROI Impact** - Time, cost, reliability metrics
7. **Risk Reduction** - Cloud-ready, tested
8. **Time to Market** - 50% faster setup
9. **What's Next** - Future capabilities
10. **Investment** - Team size, timeline
11. **Q&A**

**Key Metrics for Executives:**
- Setup time: 30 min → 15 min (50% faster)
- Code complexity: -40%
- Cloud deployment: From blocked to production-ready
- Test pass rate: 100%
- Team efficiency: Same features, less maintenance

---

## Demo Script (3-5 minutes)

### What to Show

**Scene 1: Configuration (30 sec)**
```bash
# Show config.py - only 2 MAS variables
vim config.py
```

**Scene 2: Test Suite (1 min)**
```bash
# Run tests - show 9/9 passing
python tests/test_production_readiness.py
```

**Scene 3: MAS Queries (2 min)**
```python
# Show natural language queries
from mcp_mas_client import get_mas_client

mas = get_mas_client()

# Query 1: Analytics (Genie)
print(mas.query_mas("What is the current PA approval rate?"))

# Query 2: Data (UC Functions)
print(mas.query_mas("Check eligibility for member 1001"))

# Query 3: Policy (Knowledge Assistant)  
print(mas.query_mas("What are the requirements for MRI PA?"))

# Query 4: Multi-tool (All 3!)
print(mas.query_mas(
    "Process PA for member 1001, procedure 73721. "
    "Check eligibility, get guidelines, find similar cases."
))
```

**Scene 4: Streamlit App (1 min)**
```bash
# Show the app running
./start_mcp_app.sh
# Navigate to PA page, submit a query
```

### Demo Backup Plan

**If live demo fails:**
1. Have pre-recorded video ready
2. Or show screenshots with voiceover
3. Or show GitHub code walkthrough

**Demo Checklist:**
- [ ] Test run the night before
- [ ] Test run 1 hour before presentation
- [ ] Have backup video ready
- [ ] Have offline copies of all code
- [ ] Test with venue's network/projector

---

## Presentation Delivery Tips

### Before the Talk

- [ ] Rehearse 3 times minimum
- [ ] Time yourself (aim for 80% of allotted time)
- [ ] Test all demos
- [ ] Prepare backup video
- [ ] Check projector compatibility
- [ ] Have printed notes/backup slides

### During the Talk

- **Pacing:** Slow down on technical slides, speed up on familiar concepts
- **Engagement:** Ask "Who has hit this issue?" at pain points
- **Pauses:** After key insights, pause for 2-3 seconds
- **Energy:** Match audience—technical groups appreciate detail, executives want high-level

### After the Talk

- [ ] Share slides on GitHub
- [ ] Post recording (if available)
- [ ] Answer follow-up questions via email/Twitter
- [ ] Blog about the experience
- [ ] Connect with attendees on LinkedIn

---

## Visual Assets Needed

### Diagrams
1. **Before Architecture** - 3 separate MCP clients
2. **After Architecture** - MAS orchestrator
3. **Authentication Flow** - Before vs After
4. **Metrics Comparison** - Bar chart or infographic

### Code Screenshots
1. **Before: Multiple client initialization**
2. **After: Single MAS client**
3. **Before: Manual orchestration workflow**
4. **After: Natural language MAS query**
5. **Test results: 9/9 passing**

### Demo Materials
- Pre-recorded backup video (2-3 min)
- Terminal session recording
- Streamlit app walkthrough video

---

## FAQ Preparation

### Expected Questions

**Q: How does MAS decide which tool to use?**
A: MAS uses an LLM to analyze the query and route to appropriate tools. It's trained on tool descriptions and can coordinate multiple tools for complex queries.

**Q: What if MAS routes to the wrong tool?**
A: In practice, routing accuracy is high. You can also provide more specific instructions in your query. For edge cases, you can still call tools directly.

**Q: How much does MAS cost compared to individual clients?**
A: Cost is similar—you're paying for the same underlying tools (Genie, UC Functions, Knowledge Assistant). MAS just adds orchestration on top.

**Q: Can you use MAS with non-Databricks tools?**
A: Currently, MAS is designed for Databricks tools. For external tools, you'd need a different orchestration approach.

**Q: What about latency? Is MAS slower?**
A: Minimal overhead—the orchestration adds ~100-200ms. Query execution time is dominated by the underlying tools.

**Q: Can you customize MAS routing logic?**
A: Some customization is possible through query instructions. For complex custom routing, you might need to build your own orchestration layer.

**Q: Is this production-ready?**
A: Yes! We're running it in production. 9/9 tests passing, works in cloud, handles errors gracefully.

---

## Conference Submission Abstract (250 words)

**Title:** From 3 MCP Clients to 1 Unified Orchestrator: Simplifying Healthcare AI

**Abstract:**

Building AI systems often starts simple but grows complex. We experienced this firsthand with our Prior Authorization AI system.

Our initial implementation used three Databricks MCP clients (Genie for analytics, UC Functions for data operations, Knowledge Assistant for policy search). It worked beautifully locally—processing PAs in under 30 seconds with 85% auto-approval rates.

But as we moved toward production, complexity became our enemy: 5 configuration variables, 40+ lines of authentication code, manual tool selection logic, and 11 tests to maintain. Worst of all, cloud deployment was completely broken due to authentication issues.

We migrated to Databricks Multiagent Orchestrator (MAS)—a unified endpoint that coordinates all three tools via natural language queries. The results:
• 60% less configuration (5 variables → 2)
• 87% less authentication code (40 lines → 5)
• Simplified testing (11 tests → 9)
• Cloud-ready deployment (automatic authentication)
• 100% test pass rate

The breakthrough was using Databricks SDK's built-in authentication, which works seamlessly across local, cloud, and notebook environments—no environment-specific code needed.

In this talk, we'll share:
- Before/after architecture and code comparisons
- The authentication fix that made cloud deployment work
- Three gotchas we hit (so you don't have to)
- Lessons learned from a 1-month migration

Attendees will leave with practical insights for simplifying their own AI architectures and leveraging platform capabilities to reduce complexity.

**Level:** Intermediate  
**Track:** MLOps / Architecture / Healthcare Tech  
**Code:** https://github.com/bigdatavik/healthcare-payor-ai-pa (branch: pa-mas)

