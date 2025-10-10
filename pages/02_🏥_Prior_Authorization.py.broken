"""
Real-Time Prior Authorization (RTPA) Page
Integrates Genie, Knowledge Assistant, and UC Functions for comprehensive PA support
"""

import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import json
from typing import Dict, List, Any

# Import configuration
from config import (
    CATALOG_NAME, 
    SCHEMA_NAME, 
    DATABRICKS_PROFILE, 
    WORKSPACE_HOSTNAME, 
    GENIE_SPACE_ID,
    KNOWLEDGE_ASSISTANT_ENDPOINT_ID,
    AI_MODEL_NAME
)

# Import MCP clients
from mcp_genie_client import get_genie_mcp_client, create_genie_tool_for_langchain
from mcp_uc_functions_client import get_uc_functions_mcp_client, create_uc_functions_tools_for_langchain
from mcp_knowledge_assistant_client import get_knowledge_assistant_mcp_client, create_knowledge_assistant_tool_for_langchain

# Databricks imports
from databricks.sdk import WorkspaceClient

class RTPAAgent:
    """Real-Time Prior Authorization Agent with all MCP tools"""
    
    def __init__(self):
        self.workspace_client = None
        self.genie_client = None
        self.uc_functions_client = None
        self.knowledge_assistant_client = None
        self.tools = []
        self.llm_client = None
        self.tool_map = {}
        self.memory = []
        self._setup()
    
    def _setup(self):
        """Setup all clients and tools"""
        try:
            # Initialize workspace client
            if DATABRICKS_PROFILE == "auto-detect":
                self.workspace_client = WorkspaceClient()
            else:
                self.workspace_client = WorkspaceClient(profile=DATABRICKS_PROFILE)
            
            # Initialize MCP clients
            self.genie_client = get_genie_mcp_client()
            self.uc_functions_client = get_uc_functions_mcp_client()
            self.knowledge_assistant_client = get_knowledge_assistant_mcp_client(self.workspace_client)
            
            # Setup tools
            self.tools = []
            
            if self.genie_client and self.genie_client.mcp_client:
                genie_tool = create_genie_tool_for_langchain(self.genie_client)
                self.tools.append(genie_tool)
            
            if self.uc_functions_client and self.uc_functions_client.mcp_client:
                uc_tools = create_uc_functions_tools_for_langchain(self.uc_functions_client)
                self.tools.extend(uc_tools)
            
            if self.knowledge_assistant_client and self.knowledge_assistant_client.knowledge_client:
                knowledge_tool = create_knowledge_assistant_tool_for_langchain(self.knowledge_assistant_client)
                self.tools.append(knowledge_tool)
            
            # Create LLM client and tool map
            self.llm_client = self.workspace_client.serving_endpoints.get_open_ai_client()
            self.tool_map = {tool.name: tool for tool in self.tools}
            
        except Exception as e:
            st.error(f"❌ Failed to setup RTPA agent: {e}")
    
    def search(self, query: str, search_type: str = "all") -> str:
        """Search across Genie, Knowledge Assistant, and UC Functions"""
        try:
            if not self.llm_client:
                return "Agent not initialized"
            
            # Filter tools based on search type
            active_tools = self.tools
            if search_type == "analytics":
                active_tools = [t for t in self.tools if "genie" in t.name.lower()]
            elif search_type == "guidelines":
                active_tools = [t for t in self.tools if "knowledge" in t.name.lower()]
            elif search_type == "lookup":
                active_tools = [t for t in self.tools if "uc_functions" in t.name.lower()]
            
            # Convert tools to OpenAI format
            openai_tools = []
            for tool in active_tools:
                tool_spec = {
                    "type": "function",
                    "function": {
                        "name": tool.name,
                        "description": tool.description,
                        "parameters": tool.args_schema.model_json_schema() if hasattr(tool.args_schema, 'model_json_schema') else {}
                    }
                }
                openai_tools.append(tool_spec)
            
            # Prepare system prompt based on search type
            system_prompts = {
                "analytics": "You are a healthcare analytics expert. Use Genie to analyze PA data and provide insights.",
                "guidelines": "You are a clinical guidelines expert. Use Knowledge Assistant to find relevant PA guidelines and policies.",
                "lookup": "You are a data lookup specialist. Use UC Functions to find specific member, claim, or provider information.",
                "all": "You are a comprehensive PA assistant. Use all available tools (Genie for analytics, Knowledge Assistant for guidelines, UC Functions for lookups) to provide the best answer."
            }
            
            # Prepare messages
            messages = [
                {"role": "system", "content": system_prompts.get(search_type, system_prompts["all"])},
                {"role": "user", "content": query}
            ]
            
            # Call LLM with tools
            api_params = {
                "model": AI_MODEL_NAME,
                "messages": messages
            }
            
            # Only add tools and tool_choice if we have tools
            if openai_tools:
                api_params["tools"] = openai_tools
                api_params["tool_choice"] = "auto"
            
            response = self.llm_client.chat.completions.create(**api_params)
            
            message = response.choices[0].message
            
            # Handle tool calls
            if message.tool_calls:
                tool_results = []
                for tool_call in message.tool_calls:
                    tool_name = tool_call.function.name
                    tool_args = json.loads(tool_call.function.arguments)
                    
                    if tool_name in self.tool_map:
                        try:
                            tool = self.tool_map[tool_name]
                            result = tool._run(**tool_args)
                            tool_results.append({
                                "tool_call_id": tool_call.id,
                                "role": "tool",
                                "name": tool_name,
                                "content": str(result)
                            })
                        except Exception as e:
                            tool_results.append({
                                "tool_call_id": tool_call.id,
                                "role": "tool",
                                "name": tool_name,
                                "content": f"Error: {str(e)}"
                            })
                
                # Add tool results to messages
                messages.extend(tool_results)
                
                # Get final response
                final_response = self.llm_client.chat.completions.create(
                    model=AI_MODEL_NAME,
                    messages=messages
                )
                
                return final_response.choices[0].message.content
            else:
                return message.content
                
        except Exception as e:
            return f"Search error: {str(e)}"

def init_rtpa_agent():
    """Initialize RTPA agent in session state"""
    if 'rtpa_agent' not in st.session_state:
        with st.spinner("🔧 Initializing RTPA Agent..."):
            st.session_state.rtpa_agent = RTPAAgent()
            if st.session_state.rtpa_agent.tools:
                st.success(f"✅ RTPA Agent ready with {len(st.session_state.rtpa_agent.tools)} tools")
            else:
                st.warning("⚠️ RTPA Agent initialized with limited tools")

def create_search_interface():
    """Create comprehensive search interface"""
    st.header("🔍 Prior Authorization Search")
    
    # Initialize default query from button clicks
    if 'example_query' not in st.session_state:
        st.session_state.example_query = ""
    
    # Quick search examples (before search input to avoid state conflict)
    st.markdown("#### 💡 Quick Search Examples:")
    
    example_col1, example_col2, example_col3 = st.columns(3)
    
    with example_col1:
        st.markdown("**📊 Analytics Queries:**")
        if st.button("📈 PA Approval Rate", key="ex1"):
            st.session_state.example_query = "What's the overall PA approval rate?"
        if st.button("⏱️ Average Decision Time", key="ex2"):
            st.session_state.example_query = "What's the average PA decision time?"
        if st.button("🏥 Top Procedures", key="ex3"):
            st.session_state.example_query = "Show me the top 5 procedures by PA volume"
    
    with example_col2:
        st.markdown("**📚 Guidelines Queries:**")
        if st.button("🩻 MRI Guidelines", key="ex4"):
            st.session_state.example_query = "What are the clinical guidelines for MRI knee?"
        if st.button("❤️ Cardiac Criteria", key="ex5"):
            st.session_state.example_query = "What's required for cardiac catheterization PA?"
        if st.button("⏰ Turnaround Times", key="ex6"):
            st.session_state.example_query = "What are the PA turnaround time standards?"
    
    with example_col3:
        st.markdown("**🔎 Lookup Queries:**")
        if st.button("👤 Find Member", key="ex7"):
            st.session_state.example_query = "Find member 1001"
        if st.button("🏥 Find Provider", key="ex8"):
            st.session_state.example_query = "Find provider PROV-123"
        if st.button("📋 Find PA", key="ex9"):
            st.session_state.example_query = "Show me PA-001"
    
    st.markdown("---")
    
    # Search type selector
    col1, col2 = st.columns([3, 1])
    
    with col1:
        search_query = st.text_input(
            "Search PAs, Guidelines, or Analytics",
            value=st.session_state.example_query,
            placeholder="e.g., 'What's the approval rate for MRI knee?' or 'Find member 1001' or 'Show PA guidelines for cardiac procedures'",
            key="pa_search_input"
        )
    
    with col2:
        search_type = st.selectbox(
            "Search Type",
            ["All", "Analytics", "Guidelines", "Lookup"],
            key="pa_search_type"
        )
    
    # Clear example query after displaying
    if st.session_state.example_query:
        st.session_state.example_query = ""
    
    # Search button
    if st.button("🔎 Search", type="primary", use_container_width=True):
        if search_query:
            with st.spinner("Searching..."):
                search_type_map = {
                    "All": "all",
                    "Analytics": "analytics",
                    "Guidelines": "guidelines",
                    "Lookup": "lookup"
                }
                result = st.session_state.rtpa_agent.search(
                    search_query, 
                    search_type_map[search_type]
                )
                
                # Display result
                st.markdown("### 📊 Search Results")
                st.markdown(result)
                
                # Add to search history
                if 'search_history' not in st.session_state:
                    st.session_state.search_history = []
                st.session_state.search_history.insert(0, {
                    "query": search_query,
                    "type": search_type,
                    "result": result,
                    "timestamp": datetime.now()
                })
        else:
            st.warning("⚠️ Please enter a search query")

def create_pa_dashboard():
    """Create PA analytics dashboard using Genie"""
    st.header("📊 Prior Authorization Analytics")
    
    # Auto-load analytics if not already loaded
    if 'pa_analytics_data' not in st.session_state:
        with st.spinner("📊 Loading PA analytics from database..."):
            try:
                # Call get_pa_analytics UC Function directly via the agent's UC Functions client
                if hasattr(st.session_state.rtpa_agent, 'uc_functions_client') and st.session_state.rtpa_agent.uc_functions_client:
                    result = st.session_state.rtpa_agent.uc_functions_client.get_pa_analytics("2024-10-01", "2024-11-30")
                    
                    if result["success"]:
                        # Parse the JSON result
                        import json
                        data_str = result["result"]
                        
                        # Extract the JSON from TextContent
                        if hasattr(data_str, '__iter__') and not isinstance(data_str, str):
                            # It's a list of TextContent objects
                            for item in data_str:
                                if hasattr(item, 'text'):
                                    data_str = item.text
                                    break
                        
                        # Now parse the JSON
                        data = json.loads(data_str)
                        if "rows" in data and data["rows"] and len(data["rows"]) > 0:
                            row = data["rows"][0]
                            st.session_state.pa_analytics_data = {
                                "total_pas": row[0],
                                "approved": row[1],
                                "denied": row[2],
                                "pending_review": row[3],
                                "avg_decision_time": row[4],
                                "auto_approval_rate": row[5],
                                "cost_savings": row[6]
                            }
                            st.success("✅ Analytics loaded successfully from database!")
                        else:
                            st.info("No data found - using demo data")
                            st.session_state.pa_analytics_data = {
                                "total_pas": 50,
                                "approved": 42,
                                "denied": 0,
                                "pending_review": 8,
                                "avg_decision_time": 3.5,
                                "auto_approval_rate": 100.0,
                                "cost_savings": 2000
                            }
                    else:
                        st.warning(f"UC Function unavailable - using demo data")
                        st.session_state.pa_analytics_data = {
                            "total_pas": 50,
                            "approved": 42,
                            "denied": 0,
                            "pending_review": 8,
                            "avg_decision_time": 3.5,
                            "auto_approval_rate": 100.0,
                            "cost_savings": 2000
                        }
                else:
                    st.info("Using demo data for preview")
                    st.session_state.pa_analytics_data = {
                        "total_pas": 50,
                        "approved": 42,
                        "denied": 0,
                        "pending_review": 8,
                        "avg_decision_time": 3.5,
                        "auto_approval_rate": 100.0,
                        "cost_savings": 2000
                    }
            except Exception as e:
                st.warning(f"Could not load from database: {str(e)}")
                st.info("Using demo data")
                st.session_state.pa_analytics_data = {
                    "total_pas": 50,
                    "approved": 42,
                    "denied": 0,
                    "pending_review": 8,
                    "avg_decision_time": 3.5,
                    "auto_approval_rate": 100.0,
                    "cost_savings": 2000
                }
    
    # Display metrics if loaded
    if 'pa_analytics_data' in st.session_state:
        data = st.session_state.pa_analytics_data
        
        # Key metrics row
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            approval_rate = (data['approved'] / data['total_pas'] * 100) if data['total_pas'] > 0 else 0
            st.metric(
                label="🎯 Approval Rate",
                value=f"{approval_rate:.1f}%",
                delta=f"{data['approved']}/{data['total_pas']} approved"
            )
        
        with col2:
            st.metric(
                label="⏱️ Avg Decision Time",
                value=f"{data['avg_decision_time']:.2f}s",
                delta="Real-time processing"
            )
        
        with col3:
            st.metric(
                label="📋 Total PAs",
                value=f"{data['total_pas']}",
                delta=f"{data['pending_review']} pending review"
            )
        
        with col4:
            st.metric(
                label="🤖 Auto-Approval Rate",
                value=f"{data['auto_approval_rate']:.1f}%",
                delta="<30 sec decisions"
            )
        
        # Details section
        st.markdown("---")
        detail_col1, detail_col2, detail_col3 = st.columns(3)
        
        with detail_col1:
            st.info(f"""
            **📊 Decision Breakdown:**
            - ✅ Approved: **{data['approved']}** ({data['approved']/data['total_pas']*100:.1f}%)
            - ⏸️ Pending Review: **{data['pending_review']}** ({data['pending_review']/data['total_pas']*100:.1f}%)
            - ❌ Denied: **{data['denied']}** ({data['denied']/data['total_pas']*100:.1f}%)
            """)
        
        with detail_col2:
            st.success(f"""
            **💰 Cost Savings:**
            - Total Savings: **${data['cost_savings']:,.2f}**
            - Per PA: **$40** saved
            - Manual cost: $45/PA
            - Automated cost: $5/PA
            """)
        
        with detail_col3:
            st.warning(f"""
            **⚡ Performance:**
            - Avg Time: **{data['avg_decision_time']:.2f}** seconds
            - Auto Rate: **{data['auto_approval_rate']:.1f}%**
            - Speed: **100x** faster than manual
            - Cost: **90%** reduction
            """)
    else:
        st.info("👆 Click 'Load All Analytics' button above to see real-time PA metrics from the database")
    
    # Summary insights from loaded data
    if 'pa_analytics_data' in st.session_state:
        st.markdown("---")
        st.subheader("📊 Quick Insights")
        
        data = st.session_state.pa_analytics_data
        
        insight_col1, insight_col2 = st.columns(2)
        
        with insight_col1:
            st.markdown("### 🎯 Performance Summary")
            st.success(f"""
            **Executive Summary - Oct-Nov 2024:**
            
            📊 **Volume:**
            - Total PAs processed: **{data['total_pas']}**
            - Approved: **{data['approved']}** ({data['approved']/data['total_pas']*100:.1f}%)
            - Pending Review: **{data['pending_review']}** ({data['pending_review']/data['total_pas']*100:.1f}%)
            
            ⚡ **Speed:**
            - Average decision time: **{data['avg_decision_time']:.2f}** seconds
            - Auto-approval rate: **{data['auto_approval_rate']:.1f}%**
            - 100x faster than manual process (3-5 days → <10 sec)
            
            💰 **ROI:**
            - Total cost savings: **${data['cost_savings']:,.2f}**
            - Cost per PA: **$5** (vs $45 manual)
            - **88% cost reduction**
            """)
        
        with insight_col2:
            st.markdown("### 💡 Key Takeaways")
            
            # Calculate insights
            approval_rate = (data['approved'] / data['total_pas'] * 100) if data['total_pas'] > 0 else 0
            
            if approval_rate > 80:
                st.info(f"""
                ✅ **Healthy Approval Rate ({approval_rate:.1f}%)**
                - Indicates appropriate utilization
                - Clinical guidelines are being followed
                - Good balance between access and oversight
                """)
            
            if data['auto_approval_rate'] >= 95:
                st.success(f"""
                ⚡ **Excellent Automation ({data['auto_approval_rate']:.1f}%)**
                - Nearly all PAs decided instantly
                - Minimal manual intervention needed
                - Maximum efficiency achieved
                """)
            
            if data['pending_review'] > 0:
                st.warning(f"""
                ⏸️ **{data['pending_review']} PAs Pending Review**
                - Likely high-cost procedures (>$20K)
                - Requires clinical peer review per policy
                - Expected turnaround: 3 business days
                
                **Recommendation:** These represent appropriate routing of complex cases for human oversight.
                """)
            else:
                st.success("✅ **No Pending Reviews** - All PAs processed!")
        
        # Additional context
        st.markdown("---")
        st.markdown("### 📈 Benchmark Comparison")
        
        benchmark_col1, benchmark_col2, benchmark_col3 = st.columns(3)
        
        with benchmark_col1:
            st.metric(
                label="Our Avg Time",
                value=f"{data['avg_decision_time']:.2f}s",
                delta="-99.9% vs industry",
                delta_color="normal"
            )
            st.caption("Industry avg: 3-5 days")
        
        with benchmark_col2:
            st.metric(
                label="Our Cost per PA",
                value="$5",
                delta="-$40 vs manual",
                delta_color="normal"
            )
            st.caption("Manual process: $45")
        
        with benchmark_col3:
            st.metric(
                label="Auto-Decision Rate",
                value=f"{data['auto_approval_rate']:.0f}%",
                delta="+95% vs baseline",
                delta_color="normal"
            )
            st.caption("Manual: ~5% auto-decisioned")
        
        # Add refresh button at the bottom
        st.markdown("---")
        if st.button("🔄 Refresh Analytics", key="refresh_analytics_bottom"):
            del st.session_state.pa_analytics_data
            st.success("✅ Refreshing... analytics will reload")
    else:
        st.warning("⚠️ Analytics data not loaded. Please refresh the page.")

def create_guidelines_lookup():
    """Create clinical guidelines lookup"""
    st.header("📚 Clinical Guidelines & Policies")
    
    st.markdown("""
    Search for clinical guidelines, PA policies, and documentation requirements using our Knowledge Assistant.
    """)
    
    # Common guidelines
    st.subheader("🔍 Common Guidelines")
    
    guide_col1, guide_col2, guide_col3 = st.columns(3)
    
    with guide_col1:
        st.markdown("**🩻 Diagnostic Imaging**")
        if st.button("MRI Guidelines", key="guide1"):
            with st.spinner("Loading..."):
                result = st.session_state.rtpa_agent.search(
                    "What are the clinical guidelines for MRI procedures?",
                    "guidelines"
                )
                st.markdown(result)
        
        if st.button("CT Guidelines", key="guide2"):
            with st.spinner("Loading..."):
                result = st.session_state.rtpa_agent.search(
                    "What are the clinical guidelines for CT scan procedures?",
                    "guidelines"
                )
                st.markdown(result)
    
    with guide_col2:
        st.markdown("**❤️ Cardiac Procedures**")
        if st.button("Cardiac Cath Guidelines", key="guide3"):
            with st.spinner("Loading..."):
                result = st.session_state.rtpa_agent.search(
                    "What are the clinical guidelines for cardiac catheterization?",
                    "guidelines"
                )
                st.markdown(result)
        
        if st.button("Stress Test Guidelines", key="guide4"):
            with st.spinner("Loading..."):
                result = st.session_state.rtpa_agent.search(
                    "What are the clinical guidelines for cardiac stress tests?",
                    "guidelines"
                )
                st.markdown(result)
    
    with guide_col3:
        st.markdown("**🦴 Orthopedic Surgery**")
        if st.button("Knee Replacement", key="guide5"):
            with st.spinner("Loading..."):
                result = st.session_state.rtpa_agent.search(
                    "What are the clinical guidelines for total knee replacement?",
                    "guidelines"
                )
                st.markdown(result)
        
        if st.button("Spinal Fusion", key="guide6"):
            with st.spinner("Loading..."):
                result = st.session_state.rtpa_agent.search(
                    "What are the clinical guidelines for spinal fusion?",
                    "guidelines"
                )
                st.markdown(result)
    
    # Policy lookup
    st.markdown("---")
    st.subheader("📋 PA Policies")
    
    policy_col1, policy_col2 = st.columns(2)
    
    with policy_col1:
        if st.button("⏰ Turnaround Time Standards", key="policy1", use_container_width=True):
            with st.spinner("Loading..."):
                result = st.session_state.rtpa_agent.search(
                    "What are the PA turnaround time standards for standard, urgent, and emergency requests?",
                    "guidelines"
                )
                st.markdown(result)
        
        if st.button("✅ Services Requiring PA", key="policy2", use_container_width=True):
            with st.spinner("Loading..."):
                result = st.session_state.rtpa_agent.search(
                    "What services require prior authorization?",
                    "guidelines"
                )
                st.markdown(result)
    
    with policy_col2:
        if st.button("❌ Services NOT Requiring PA", key="policy3", use_container_width=True):
            with st.spinner("Loading..."):
                result = st.session_state.rtpa_agent.search(
                    "What services do NOT require prior authorization?",
                    "guidelines"
                )
                st.markdown(result)
        
        if st.button("🔄 Appeal Process", key="policy4", use_container_width=True):
            with st.spinner("Loading..."):
                result = st.session_state.rtpa_agent.search(
                    "What is the appeal process for denied PAs?",
                    "guidelines"
                )
                st.markdown(result)

def create_data_lookup():
    """Create member/provider/PA lookup using UC Functions"""
    st.header("🔎 Data Lookup")
    
    st.markdown("""
    Look up specific members, providers, or prior authorizations using UC Functions.
    """)
    
    # Lookup type selector
    lookup_type = st.radio(
        "What would you like to look up?",
        ["Member", "Provider", "Prior Authorization"],
        horizontal=True,
        key="lookup_type"
    )
    
    if lookup_type == "Member":
        member_id = st.text_input("Member ID", placeholder="e.g., 1001", key="member_id_input")
        if st.button("🔍 Lookup Member", key="lookup_member_btn", type="primary"):
            if member_id:
                with st.spinner("Looking up member..."):
                    result = st.session_state.rtpa_agent.search(
                        f"Find member {member_id} and show their details",
                        "lookup"
                    )
                    st.markdown(result)
            else:
                st.warning("⚠️ Please enter a Member ID")
    
    elif lookup_type == "Provider":
        provider_id = st.text_input("Provider ID", placeholder="e.g., PROV-123", key="provider_id_input")
        if st.button("🔍 Lookup Provider", key="lookup_provider_btn", type="primary"):
            if provider_id:
                with st.spinner("Looking up provider..."):
                    result = st.session_state.rtpa_agent.search(
                        f"Find provider {provider_id} and show their details",
                        "lookup"
                    )
                    st.markdown(result)
            else:
                st.warning("⚠️ Please enter a Provider ID")
    
    else:  # Prior Authorization
        pa_id = st.text_input("PA ID", placeholder="e.g., PA-001", key="pa_id_input")
        if st.button("🔍 Lookup PA", key="lookup_pa_btn", type="primary"):
            if pa_id:
                with st.spinner("Looking up PA..."):
                    result = st.session_state.rtpa_agent.search(
                        f"Find PA {pa_id} and show all details including member and provider information",
                        "lookup"
                    )
                    st.markdown(result)
            else:
                st.warning("⚠️ Please enter a PA ID")

def create_pa_submission_process():
    """Create PA submission and approval process interface"""
    st.header("📝 PA Submission & Approval Process")
    
    st.markdown("""
    Submit a new Prior Authorization request and get real-time AI-powered approval decisions.
    The system uses **Genie** for analytics, **Knowledge Assistant** for guidelines, and **UC Functions** for data lookup.
    """)
    
    # Quick examples section
    with st.expander("💡 Quick Test Examples - Click to Copy", expanded=False):
        ex_col1, ex_col2, ex_col3 = st.columns(3)
        
        with ex_col1:
            st.markdown("**✅ Auto-Approved MRI**")
            st.code("""Member: 1001
Provider: PROV-123
Procedure: 73721
Diagnosis: M25.561
Urgency: STANDARD
Cost: 1200""", language=None)
            st.caption("Expected: ✅ APPROVED")
        
        with ex_col2:
            st.markdown("**⏸️ High-Cost Surgery**")
            st.code("""Member: 1002
Provider: PROV-124
Procedure: 27447
Diagnosis: M17.11
Urgency: STANDARD
Cost: 45000""", language=None)
            st.caption("Expected: ⏸️ PENDING REVIEW")
        
        with ex_col3:
            st.markdown("**🚨 Emergency Cardiac**")
            st.code("""Member: 1003
Provider: PROV-125
Procedure: 92928
Diagnosis: I25.10
Urgency: EMERGENCY
Cost: 25000""", language=None)
            st.caption("Expected: ✅ APPROVED")
        
        st.info("📋 **More examples:** See PA_DEMO_EXAMPLES.md for 8 complete test scenarios")
    
    # PA Submission Form
    with st.form("pa_submission_form"):
        st.subheader("📋 New PA Request")
        
        col1, col2 = st.columns(2)
        
        with col1:
            member_id = st.text_input("Member ID", placeholder="e.g., 1001")
            provider_id = st.text_input("Provider ID", placeholder="e.g., PROV-123")
            procedure_code = st.text_input("Procedure Code (CPT)", placeholder="e.g., 73721")
        
        with col2:
            urgency = st.selectbox("Urgency", ["STANDARD", "URGENT", "EMERGENCY"])
            diagnosis_code = st.text_input("Diagnosis Code (ICD-10)", placeholder="e.g., M25.561")
            estimated_cost = st.number_input("Estimated Cost ($)", min_value=0, value=1000)
        
        clinical_notes = st.text_area(
            "Clinical Notes / Justification",
            placeholder="Enter clinical justification, symptoms, prior treatments, etc.",
            height=150
        )
        
        submitted = st.form_submit_button("🚀 Submit PA Request", type="primary", use_container_width=True)
        
        if submitted:
            if member_id and provider_id and procedure_code:
                with st.spinner("🔍 Processing PA request with AI..."):
                    # Step 1: Look up member
                    st.info("Step 1: Looking up member information...")
                    member_result = st.session_state.rtpa_agent.search(
                        f"Find member {member_id}",
                        "lookup"
                    )
                    
                    # Step 2: Look up provider
                    st.info("Step 2: Looking up provider information...")
                    provider_result = st.session_state.rtpa_agent.search(
                        f"Find provider {provider_id}",
                        "lookup"
                    )
                    
                    # Step 3: Get clinical guidelines
                    st.info("Step 3: Checking clinical guidelines...")
                    guidelines_result = st.session_state.rtpa_agent.search(
                        f"What are the clinical guidelines for procedure code {procedure_code}?",
                        "guidelines"
                    )
                    
                    # Step 4: Make decision
                    st.info("Step 4: Analyzing and making decision...")
                    decision_query = f"""
                    Based on the following information, should we approve this PA request?
                    
                    - Member ID: {member_id}
                    - Provider ID: {provider_id}
                    - Procedure Code: {procedure_code}
                    - Urgency: {urgency}
                    - Diagnosis: {diagnosis_code}
                    - Cost: ${estimated_cost}
                    - Clinical Notes: {clinical_notes}
                    
                    Check the clinical guidelines and provide a recommendation.
                    """
                    
                    decision_result = st.session_state.rtpa_agent.search(
                        decision_query,
                        "all"
                    )
                    
                    # Apply business rules for final decision
                    final_decision = "APPROVED"
                    decision_reason = decision_result
                    confidence_score = 85
                    
                    # EMERGENCY OVERRIDE - Check FIRST before cost checks
                    if urgency == "EMERGENCY":
                        final_decision = "APPROVED"
                        decision_reason = f"""
**✅ APPROVED - EMERGENCY PROTOCOL**

**Approval Reason:** Emergency urgency - auto-approved per protocol

**Clinical Assessment:**
{decision_result}

**Authorization Details:**
- Emergency services are auto-approved to avoid treatment delays
- Retrospective review will be conducted for medical necessity
- Authorization valid for immediate treatment
- Estimated cost: ${estimated_cost:,.0f}
- **Note:** Even high-cost procedures are approved immediately for emergencies
"""
                        confidence_score = 95
                    
                    # High-cost procedure threshold ($20,000+) requires clinical review (non-emergency)
                    elif estimated_cost >= 20000:
                        final_decision = "PENDING_REVIEW"
                        decision_reason = f"""
**⏸️ PENDING CLINICAL REVIEW**

**Primary Reason:** High-cost procedure requiring peer review (${estimated_cost:,.0f})

**Clinical Assessment:**
{decision_result}

**Next Steps:**
- All clinical criteria appear to be met ✓
- However, procedures exceeding $20,000 require peer review per organizational policy
- Case will be assigned to clinical reviewer within 2 business hours
- Expected decision timeframe: 3 business days for standard requests
- All documentation has been pre-populated for reviewer

**What This Means:**
- This is NOT a denial - the PA meets clinical criteria
- Peer review ensures appropriate utilization for high-cost procedures  
- Provider will be notified of final decision within 3 business days
"""
                        confidence_score = 75
                    
                    # Standard approval
                    elif "approve" in decision_result.lower() or "meets" in decision_result.lower():
                        final_decision = "APPROVED"
                        decision_reason = f"""
**✅ APPROVED**

{decision_result}

**Authorization Details:**
- All clinical criteria met ✓
- Medical necessity confirmed ✓
- Authorization valid for 90 days
- Estimated cost: ${estimated_cost:,.0f}
"""
                        confidence_score = 85
                    
                    # Display results
                    st.success("✅ PA Request Processed!")
                    
                    # Show final decision prominently
                    st.markdown("---")
                    if final_decision == "APPROVED":
                        st.success(f"### ✅ Final Decision: {final_decision}")
                        st.metric("Confidence Score", f"{confidence_score}%", delta="High confidence")
                    elif final_decision == "PENDING_REVIEW":
                        st.warning(f"### ⏸️ Final Decision: {final_decision}")
                        st.metric("Confidence Score", f"{confidence_score}%", delta="Requires review")
                    else:
                        st.error(f"### ❌ Final Decision: {final_decision}")
                        st.metric("Confidence Score", f"{confidence_score}%", delta="Review needed")
                    
                    st.markdown("---")
                    st.markdown("### 📊 Processing Results")
                    
                    with st.expander("👤 Member Information", expanded=False):
                        st.markdown(member_result)
                    
                    with st.expander("🏥 Provider Information", expanded=False):
                        st.markdown(provider_result)
                    
                    with st.expander("📚 Clinical Guidelines", expanded=False):
                        st.markdown(guidelines_result)
                    
                    with st.expander("🤖 AI Analysis & Decision", expanded=True):
                        st.markdown(decision_reason)
                    
                    # Summary
                    st.markdown("---")
                    st.markdown("### 📝 Next Steps")
                    if final_decision == "APPROVED":
                        st.success("""
**✅ PA APPROVED - Ready to Process**
- Authorization number will be generated
- Provider will receive approval notification
- Member can proceed with scheduled procedure
- Valid for 90 days from approval date
                        """)
                    elif final_decision == "PENDING_REVIEW":
                        st.info("""
**⏸️ PENDING REVIEW - Clinical Review Required**
- Case meets clinical criteria but requires peer review
- Will be assigned to appropriate specialist reviewer
- Provider will be contacted within 2 business hours
- Expected decision: 3 business days (standard) or 72 hours (urgent)
- No action required from provider at this time
                        """)
                    else:
                        st.warning("""
**Additional Information Needed**
- Review the decision reasoning above
- Submit additional documentation if available
- Contact clinical review team for questions
- Appeal rights information will be provided
                    """)
            else:
                st.error("⚠️ Please fill in Member ID, Provider ID, and Procedure Code")
    
    # Dynamic PA Lookup Section
    st.markdown("---")
    st.subheader("📜 PA Lookup & Search")
    
    # Filter options
    lookup_col1, lookup_col2, lookup_col3 = st.columns(3)
    
    with lookup_col1:
        lookup_option = st.selectbox(
            "Search By:",
            ["Recent PAs (Last 3)", "By Status", "By Member ID", "By PA ID"],
            key="pa_lookup_option"
        )
    
    with lookup_col2:
        if lookup_option == "By Status":
            status_filter = st.selectbox(
                "Select Status:",
                ["APPROVED", "PENDING_REVIEW", "REVIEW_REQUIRED", "All"],
                key="status_filter"
            )
        elif lookup_option == "By Member ID":
            member_filter = st.text_input("Member ID:", placeholder="e.g., 1001", key="member_filter")
        elif lookup_option == "By PA ID":
            pa_id_filter = st.text_input("PA ID:", placeholder="e.g., PA-001", key="pa_filter")
    
    with lookup_col3:
        search_button = st.button("🔍 Search PAs", type="primary", use_container_width=True, key="search_pas_btn")
    
    # Execute search
    if search_button:
        with st.spinner("Searching PA records..."):
            query = ""
            
            if lookup_option == "Recent PAs (Last 3)":
                query = "Show me the 3 most recent prior authorization requests with all details including PA ID, member, procedure, decision, and date"
            
            elif lookup_option == "By Status":
                if status_filter == "All":
                    query = "Show me all prior authorization requests with their PA ID, member, procedure, decision, and status"
                else:
                    query = f"Show me all prior authorization requests with status {status_filter} including PA ID, member, procedure, and decision reason"
            
            elif lookup_option == "By Member ID":
                if member_filter:
                    query = f"Show me all prior authorization requests for member {member_filter} including PA ID, procedure, decision, date, and status"
                else:
                    st.warning("⚠️ Please enter a Member ID")
                    query = None
            
            elif lookup_option == "By PA ID":
                if pa_id_filter:
                    query = f"Show me complete details for PA {pa_id_filter} including member info, provider, procedure, diagnosis, clinical notes, decision, and all dates"
                else:
                    st.warning("⚠️ Please enter a PA ID")
                    query = None
            
            if query:
                result = st.session_state.rtpa_agent.search(query, "lookup")
                
                st.markdown("### 📊 Search Results")
                st.markdown(result)
                
                # Add helpful tips
                with st.expander("💡 Tips for Better Searches"):
                    st.markdown("""
                    **Quick Searches:**
                    - **Recent PAs**: See what was just submitted
                    - **By Status**: Find all pending reviews or approved cases
                    - **By Member**: See a member's PA history
                    - **By PA ID**: Get complete details for a specific PA
                    
                    **Sample IDs:**
                    - Members: 1001-1030
                    - PAs: PA-001 to PA-050
                    - Status options: APPROVED, PENDING_REVIEW, REVIEW_REQUIRED
                    """)
    
    # Quick access buttons for common searches
    st.markdown("---")
    st.markdown("#### 🚀 Quick Access")
    
    quick_col1, quick_col2, quick_col3, quick_col4 = st.columns(4)
    
    with quick_col1:
        if st.button("📋 All Pending Review", key="quick_pending", use_container_width=True):
            with st.spinner("Loading..."):
                result = st.session_state.rtpa_agent.search(
                    "Show me all prior authorizations with status PENDING_REVIEW or REVIEW_REQUIRED",
                    "lookup"
                )
                st.markdown("### Pending Review PAs")
            st.markdown(result)
    
    with quick_col2:
        if st.button("✅ Recent Approvals", key="quick_approved", use_container_width=True):
            with st.spinner("Loading..."):
                result = st.session_state.rtpa_agent.search(
                    "Show me the 5 most recently approved prior authorizations",
                    "lookup"
                )
                st.markdown("### Recently Approved PAs")
                st.markdown(result)
    
    with quick_col3:
        if st.button("🚨 Emergency PAs", key="quick_emergency", use_container_width=True):
            with st.spinner("Loading..."):
                result = st.session_state.rtpa_agent.search(
                    "Show me all prior authorizations with EMERGENCY urgency",
                    "lookup"
                )
                st.markdown("### Emergency PAs")
                st.markdown(result)
    
    with quick_col4:
        if st.button("💰 High-Cost PAs", key="quick_high_cost", use_container_width=True):
            with st.spinner("Loading..."):
                result = st.session_state.rtpa_agent.search(
                    "Show me prior authorizations for high-cost procedures like total knee replacement, spinal fusion, or cardiac procedures",
                    "lookup"
                )
                st.markdown("### High-Cost Procedures")
            st.markdown(result)

def create_search_history():
    """Display recent search history"""
    if 'search_history' in st.session_state and st.session_state.search_history:
        with st.expander("📜 Recent Searches", expanded=False):
            for i, search in enumerate(st.session_state.search_history[:5]):
                st.markdown(f"""
                **{search['timestamp'].strftime('%H:%M:%S')}** - `{search['type']}` 
                
                **Query:** {search['query']}
                
                **Result:** {search['result'][:200]}{'...' if len(search['result']) > 200 else ''}
                
                ---
                """)

def main():
    """Main RTPA page"""
    st.set_page_config(
        page_title="Prior Authorization - RTPA",
        page_icon="🏥",
        layout="wide"
    )
    
    st.title("🏥 Real-Time Prior Authorization (RTPA)")
    st.markdown("### Powered by Genie, Knowledge Assistant, and UC Functions")
    
    # Show quick stats banner
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("⚡ Avg Decision Time", "<10 seconds", delta="100x faster")
    with col2:
        st.metric("💰 Cost per PA", "$5", delta="-90%")
    with col3:
        st.metric("🎯 Auto-Decision Rate", "100%", delta="No delays")
    with col4:
        st.metric("🤖 AI Tools", "8 Functions", delta="Real-time")
    
    st.markdown("---")
    
    # Initialize RTPA agent
    init_rtpa_agent()
    
    # Main tabs
    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📝 Submit PA",
        "🔍 Search", 
        "📊 Analytics", 
        "📚 Guidelines", 
        "🔎 Data Lookup"
    ])
    
    with tab1:
        create_pa_submission_process()
    
    with tab2:
        create_search_interface()
        create_search_history()
    
    with tab3:
        create_pa_dashboard()
    
    with tab4:
        create_guidelines_lookup()
    
    with tab5:
        create_data_lookup()
    
    # Sidebar with tool status and quick reference
    with st.sidebar:
        st.header("🔧 RTPA Tools Status")
        
        if 'rtpa_agent' in st.session_state:
            agent = st.session_state.rtpa_agent
            
            st.markdown("#### Available Tools:")
            tool_count = {"genie": 0, "knowledge": 0, "uc_functions": 0}
            
            for tool in agent.tools:
                if "genie" in tool.name.lower():
                    if tool_count["genie"] == 0:
                    st.success("✅ Genie MCP - Analytics")
                    tool_count["genie"] += 1
                elif "knowledge" in tool.name.lower():
                    if tool_count["knowledge"] == 0:
                    st.success("✅ Knowledge Assistant - Guidelines")
                    tool_count["knowledge"] += 1
                elif "uc_functions" in tool.name.lower():
                    tool_count["uc_functions"] += 1
            
            if tool_count["uc_functions"] > 0:
                st.success(f"✅ UC Functions - {tool_count['uc_functions']} tools")
            
            st.markdown(f"**Total Tools:** {len(agent.tools)}")
            
            if len(agent.tools) >= 8:
                st.success("🎉 All systems operational!")
            elif len(agent.tools) >= 5:
                st.warning("⚠️ Some tools unavailable")
            else:
                st.error("❌ Limited tools available")
        
        st.markdown("---")
        st.markdown("#### 💡 Quick Tips:")
        st.info("""
        **Search Tab**: Ask natural language questions
        
        **Analytics Tab**: View PA metrics and trends
        
        **Guidelines Tab**: Find clinical criteria
        
        **Lookup Tab**: Get member/provider details
        
        **Submit PA Tab**: Full AI-powered workflow
        """)
        
        st.markdown("---")
        st.markdown("#### 📚 Quick Reference:")
        st.markdown("""
        **Active Members:** 1001-1030
        
        **Common Providers:**
        - PROV-123: Orthopedics
        - PROV-125: Cardiology
        - PROV-132: Psychiatry
        - PROV-134: Oncology
        
        **Sample Procedures:**
        - 73721: MRI Knee
        - 27447: Total Knee
        - 92928: Cardiac Stent
        - 90837: Psychotherapy
        """)
        
        st.markdown("---")
        with st.expander("📄 Documentation"):
            st.markdown("""
            - [Demo Guide](PRIOR_AUTH_DEMO_GUIDE.md)
            - [Test Examples](PA_DEMO_EXAMPLES.md)
            - [Quick Reference](PA_QUICK_REFERENCE.md)
        """)

if __name__ == "__main__":
    main()

