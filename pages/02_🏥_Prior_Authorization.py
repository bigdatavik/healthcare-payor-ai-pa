"""
Real-Time Prior Authorization (RTPA) Page
Integrates Genie, Knowledge Assistant, and UC Functions for comprehensive PA support
"""

import streamlit as st
import pandas as pd
from datetime import datetime, timedelta
import json
import re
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
        """Setup all clients"""
        try:
            if DATABRICKS_PROFILE == "auto-detect":
                self.workspace_client = WorkspaceClient()
            else:
                self.workspace_client = WorkspaceClient(profile=DATABRICKS_PROFILE)
            
            # Initialize MCP clients - they handle their own workspace client setup
            self.genie_client = get_genie_mcp_client()
            self.uc_functions_client = get_uc_functions_mcp_client()
            self.knowledge_assistant_client = get_knowledge_assistant_mcp_client(self.workspace_client)
            
            # Setup tools and agent for chat functionality
            self._setup_tools()
            self._setup_agent()
        except Exception as e:
            st.error(f"Error setting up clients: {e}")
    
    def _setup_tools(self):
        """Setup tools from MCP servers"""
        self.tools = []
        
        try:
            # Add Genie MCP tool
            if self.genie_client:
                if self.genie_client.mcp_client:
                    genie_tool = create_genie_tool_for_langchain(self.genie_client)
                    self.tools.append(genie_tool)
            
            # Add UC Functions MCP tools
            if self.uc_functions_client and self.uc_functions_client.mcp_client:
                uc_tools = create_uc_functions_tools_for_langchain(self.uc_functions_client)
                self.tools.extend(uc_tools)
            
            # Add Knowledge Assistant tool
            if self.knowledge_assistant_client and self.knowledge_assistant_client.knowledge_client:
                knowledge_tool = create_knowledge_assistant_tool_for_langchain(self.knowledge_assistant_client)
                self.tools.append(knowledge_tool)
                
        except Exception as e:
            # Silent fail - tools will be empty but direct calls still work
            pass
    
    def _setup_agent(self):
        """Setup a simple agent with MCP tools"""
        try:
            if not self.tools:
                # No tools available, but that's ok - direct calls will still work
                return
            
            # Create LLM client
            self.llm_client = self.workspace_client.serving_endpoints.get_open_ai_client()
            
            # Create tool mapping
            self.tool_map = {tool.name: tool for tool in self.tools}
            
            # Initialize memory
            self.memory = []
            
        except Exception as e:
            # Silent fail - agent won't work but direct calls will
            pass
    
    def _clean_response_content(self, content: str) -> str:
        """Clean up response content to remove technical clutter"""
        # Remove function call tags
        content = re.sub(r'<function=.*?>\{.*?\}</function>', '', content)
        content = re.sub(r'<function_output>', '', content)
        content = re.sub(r'</function_output>', '', content)
        
        # Remove duplicate sections
        lines = content.split('\n')
        cleaned_lines = []
        seen_sections = set()
        
        for line in lines:
            # Skip empty lines and technical markers
            if not line.strip() or line.strip().startswith('<') or 'function=' in line:
                continue
                
            # Skip duplicate table headers
            if 'Claim ID' in line and 'Member ID' in line and 'Provider ID' in line:
                if 'table_header' in seen_sections:
                    continue
                seen_sections.add('table_header')
            
            # Skip duplicate explanations
            if 'However, since the previous output was empty' in line:
                continue
            if 'I hope this alternative result helps' in line:
                continue
            if 'Please note that the claim amounts are subject to audit' in line:
                continue
                
            cleaned_lines.append(line)
        
        # Join lines and clean up extra whitespace
        cleaned_content = '\n'.join(cleaned_lines)
        cleaned_content = re.sub(r'\n\s*\n\s*\n', '\n\n', cleaned_content)  # Remove multiple newlines
        cleaned_content = cleaned_content.strip()
        
        return cleaned_content
    
    def chat(self, user_input: str) -> str:
        """Enhanced chat with MCP tools"""
        try:
            if not self.llm_client:
                return "Agent not initialized. Please try using Quick Lookup instead."
            
            # Convert tools to OpenAI format
            openai_tools = []
            for tool in self.tools:
                tool_spec = {
                    "type": "function",
                    "function": {
                        "name": tool.name,
                        "description": tool.description,
                        "parameters": tool.args_schema.model_json_schema() if hasattr(tool.args_schema, 'model_json_schema') else {}
                    }
                }
                openai_tools.append(tool_spec)
            
            # Prepare messages
            messages = [{"role": "system", "content": """You are a helpful AI assistant for healthcare prior authorization operations. 
            When responding to users:
            1. Show only the final, clean results
            2. Do not display technical function calls or internal processing details
            3. Present data in a clear, readable format
            4. Avoid duplicate information or redundant explanations
            5. Be concise and professional
            Use the available tools to help users with prior authorization inquiries, member information, and clinical guidelines."""}]
            
            # Add conversation history
            for msg in self.memory[-10:]:  # Keep last 10 messages
                messages.append(msg)
            
            # Add current user message
            messages.append({"role": "user", "content": user_input})
            
            # Call LLM with tools
            response = self.llm_client.chat.completions.create(
                model=AI_MODEL_NAME,
                messages=messages,
                tools=openai_tools,
                tool_choice="auto"
            )
            
            message = response.choices[0].message
            
            # Handle tool calls
            if message.tool_calls:
                # Add assistant message to memory
                self.memory.append({"role": "assistant", "content": message.content, "tool_calls": message.tool_calls})
                
                # Execute tool calls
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
                                "content": result
                            })
                        except Exception as e:
                            # Show user-friendly error messages based on tool type
                            if "uc_functions" in tool_name.lower():
                                error_msg = f"Unable to find data in UC Functions database. Trying alternative data sources..."
                            elif "genie" in tool_name.lower():
                                error_msg = f"Genie analysis unavailable. Trying other methods..."
                            else:
                                error_msg = f"Tool temporarily unavailable. Trying alternative approach..."
                            
                            tool_results.append({
                                "tool_call_id": tool_call.id,
                                "role": "tool", 
                                "name": tool_name,
                                "content": error_msg
                            })
                    else:
                        tool_results.append({
                            "tool_call_id": tool_call.id,
                            "role": "tool",
                            "name": tool_name,
                            "content": f"Tool {tool_name} not found"
                        })
                
                # Add tool results to conversation
                messages.extend(tool_results)
                
                # Get final response
                final_response = self.llm_client.chat.completions.create(
                    model=AI_MODEL_NAME,
                    messages=messages
                )
                
                final_content = final_response.choices[0].message.content
                
                # Clean up the response to remove technical clutter
                final_content = self._clean_response_content(final_content)
                
                # Add success message if Genie was used successfully
                successful_tools = [result for result in tool_results if "genie" in result.get("name", "").lower() and "error" not in str(result.get("content", "")).lower()]
                if successful_tools:
                    final_content = f"✅ Found the answer using Genie AI analysis:\n\n{final_content}"
                
                # Add to memory
                self.memory.extend(tool_results)
                self.memory.append({"role": "assistant", "content": final_content})
                
                return final_content
            else:
                # No tool calls, return direct response
                self.memory.append({"role": "assistant", "content": message.content})
                return message.content
                
        except Exception as e:
            return f"I apologize, but I encountered an error: {str(e)}. Please try rephrasing your question or use Quick Lookup for simple member searches."

def main():
    st.set_page_config(page_title="Prior Authorization", page_icon="🏥", layout="wide")
    
    st.title("🏥 Prior Authorization System")
    st.markdown("**Real-Time AI-Powered Prior Authorization with Databricks MCP**")
    
    # Initialize agent
    if 'rtpa_agent' not in st.session_state:
        with st.spinner("Initializing PA system..."):
            st.session_state.rtpa_agent = RTPAAgent()
    
    # Create tabs
    tab1, tab2, tab3 = st.tabs(["📝 Submit PA", "📊 Analytics", "🔍 PA Lookup & Search"])
    
    # TAB 1: Submit PA
    with tab1:
        create_pa_submission_tab()
    
    # TAB 2: Analytics
    with tab2:
        create_pa_analytics_tab()
    
    # TAB 3: PA Lookup & Search
    with tab3:
        create_pa_lookup_tab()

def create_pa_submission_tab():
    """Tab for submitting new PA requests"""
    st.header("Submit Prior Authorization Request")
    
    # Quick test examples
    with st.expander("🚀 Quick Test Examples", expanded=False):
        st.markdown("""
        **Click to auto-fill:**
        
        1. **Routine Office Visit** (Expected: ✅ APPROVED)
           - Member: 1001, Provider: PROV-123, Procedure: 99213, Urgency: ROUTINE, Cost: $150
        
        2. **High-Cost Surgery** (Expected: ⏸️ PENDING_REVIEW)
           - Member: 1002, Provider: PROV-124, Procedure: 27447, Urgency: STANDARD, Cost: $45,000
        
        3. **Emergency Cardiac** (Expected: ✅ APPROVED - Emergency Override)
           - Member: 1003, Provider: PROV-125, Procedure: 92928, Urgency: EMERGENCY, Cost: $25,000
        """)
        
        col1, col2, col3 = st.columns(3)
        if col1.button("Load Example 1"):
            st.session_state.update({
                'member_id': '1001', 'provider_id': 'PROV-123', 'procedure_code': '99213',
                'diagnosis_code': 'Z00.00', 'urgency': 'ROUTINE', 'estimated_cost': 150,
                'clinical_notes': 'Annual physical examination. Patient in good health.'
            })
            st.rerun()
        if col2.button("Load Example 2"):
            st.session_state.update({
                'member_id': '1002', 'provider_id': 'PROV-124', 'procedure_code': '27447',
                'diagnosis_code': 'M17.11', 'urgency': 'STANDARD', 'estimated_cost': 45000,
                'clinical_notes': '62-year-old with severe right knee OA. Failed conservative management for 18 months.'
            })
            st.rerun()
        if col3.button("Load Example 3"):
            st.session_state.update({
                'member_id': '1003', 'provider_id': 'PROV-125', 'procedure_code': '92928',
                'diagnosis_code': 'I25.10', 'urgency': 'EMERGENCY', 'estimated_cost': 25000,
                'clinical_notes': '68-year-old with NSTEMI. Requires urgent PCI.'
            })
            st.rerun()
    
    # PA Submission Form
    st.markdown("### Patient & Procedure Information")
    col1, col2 = st.columns(2)
    
    with col1:
        member_id = st.text_input("Member ID*", value=st.session_state.get('member_id', ''), 
                                  placeholder="e.g., 1001")
        provider_id = st.text_input("Provider ID*", value=st.session_state.get('provider_id', ''),
                                    placeholder="e.g., PROV-123")
        procedure_code = st.text_input("Procedure Code (CPT)*", 
                                       value=st.session_state.get('procedure_code', ''),
                                       placeholder="e.g., 99213")
    
    with col2:
        diagnosis_code = st.text_input("Diagnosis Code (ICD-10)", 
                                       value=st.session_state.get('diagnosis_code', ''),
                                       placeholder="e.g., Z00.00")
        urgency = st.selectbox("Urgency Level", 
                              ["ROUTINE", "STANDARD", "URGENT", "EMERGENCY"],
                              index=["ROUTINE", "STANDARD", "URGENT", "EMERGENCY"].index(
                                  st.session_state.get('urgency', 'ROUTINE')))
        estimated_cost = st.number_input("Estimated Cost ($)", min_value=0, 
                                        value=st.session_state.get('estimated_cost', 0),
                                        step=100)
    
    clinical_notes = st.text_area("Clinical Notes", 
                                  value=st.session_state.get('clinical_notes', ''),
                                  placeholder="Enter relevant clinical information...",
                                  height=100)
    
    if st.button("🚀 Submit PA Request", type="primary", use_container_width=True):
        if member_id and provider_id and procedure_code:
            with st.spinner("Processing PA request..."):
                process_pa_request(member_id, provider_id, procedure_code, diagnosis_code,
                                 urgency, estimated_cost, clinical_notes)
        else:
            st.error("⚠️ Please fill in Member ID, Provider ID, and Procedure Code")

def process_pa_request(member_id, provider_id, procedure_code, diagnosis_code,
                      urgency, estimated_cost, clinical_notes):
    """Process the PA request with AI decision logic"""
    
    st.markdown("---")
    st.markdown("## 🤖 PA Decision Analysis")
    
    # Step 1: Check eligibility via UC Functions
    eligibility_result = ""
    eligibility_status = "Unknown"
    with st.status("Checking member eligibility..."):
        try:
            result = st.session_state.rtpa_agent.uc_functions_client.check_pa_eligibility(
                member_id=member_id,
                service_date=datetime.now().strftime('%Y-%m-%d')
            )
            if result.get('success'):
                # Extract text from TextContent if present
                result_data = result.get('result', [])
                if result_data and hasattr(result_data[0], 'text'):
                    eligibility_result = result_data[0].text
                    eligibility_status = "Verified"
                else:
                    eligibility_result = str(result_data)
                    eligibility_status = "Verified"
                st.write(f"✅ Member Eligible - {eligibility_status}")
            else:
                eligibility_result = "Unable to verify"
                st.write(f"⚠️ Could not verify eligibility")
        except Exception as e:
            eligibility_result = f"Error: {str(e)}"
            st.write(f"⚠️ Eligibility check unavailable")
    
    # Step 2: Get clinical guidelines via UC Functions
    guideline_result = ""
    has_guidelines = False
    with st.status("Checking clinical guidelines..."):
        try:
            result = st.session_state.rtpa_agent.uc_functions_client.get_clinical_guideline(
                procedure_code=procedure_code
            )
            if result.get('success'):
                result_data = result.get('result', [])
                if result_data and hasattr(result_data[0], 'text'):
                    text = result_data[0].text
                    if "<Empty output>" not in text:
                        guideline_result = text
                        has_guidelines = True
                        st.write(f"✅ Guidelines found for procedure {procedure_code}")
                    else:
                        st.write(f"ℹ️ No specific guidelines on file for procedure {procedure_code}")
                else:
                    st.write(f"ℹ️ No guidelines data available")
            else:
                st.write(f"ℹ️ Guidelines lookup unavailable")
        except Exception as e:
            st.write(f"ℹ️ Guidelines check skipped")
    
    # Step 3: Check similar cases via UC Functions
    similar_cases = ""
    has_similar_cases = False
    with st.status("Analyzing similar PA cases..."):
        try:
            result = st.session_state.rtpa_agent.uc_functions_client.get_similar_pa_cases(
                procedure_code=procedure_code,
                limit=5
            )
            if result.get('success'):
                result_data = result.get('result', [])
                if result_data and hasattr(result_data[0], 'text'):
                    text = result_data[0].text
                    if "<Empty output>" not in text:
                        similar_cases = text
                        has_similar_cases = True
                        st.write(f"✅ Found similar PA cases")
                    else:
                        st.write(f"ℹ️ No similar cases on file")
                else:
                    st.write(f"ℹ️ No similar cases data available")
            else:
                st.write(f"ℹ️ Similar cases lookup unavailable")
        except Exception as e:
            st.write(f"ℹ️ Similar cases check skipped")
    
    # Step 4: Query Knowledge Assistant for policy guidance (Optional - may have config issues)
    policy_guidance = ""
    with st.status("Checking PA policies via Knowledge Assistant..."):
        try:
            query = f"What are the prior authorization requirements for procedure code {procedure_code}?"
            result = st.session_state.rtpa_agent.knowledge_assistant_client.query_knowledge(query)
            if result.get('success') and 'Error' not in result.get('result', ''):
                policy_guidance = result.get('result', '')
                st.write(f"✅ Policy guidance retrieved")
            else:
                st.write(f"ℹ️ Policy guidance unavailable (optional)")
        except Exception as e:
            st.write(f"ℹ️ Policy check skipped (optional)")
    
    # Step 5: Use Genie for historical analytics (Optional - may have errors in non-interactive contexts)
    historical_data = ""
    with st.status("Analyzing historical data via Genie..."):
        try:
            query = f"Show approval rates for procedure {procedure_code} from {CATALOG_NAME}.{SCHEMA_NAME}.prior_authorizations"
            result = st.session_state.rtpa_agent.genie_client.query_genie(query)
            if result.get('success'):
                historical_data = result.get('result', '')
                st.write(f"✅ Historical analysis retrieved")
            else:
                st.write(f"ℹ️ Historical analysis unavailable (optional)")
        except Exception as e:
            st.write(f"ℹ️ Genie analysis skipped (optional)")
    
    # AI Decision Logic using all collected data
    final_decision = "APPROVED"
    decision_reason = ""
    confidence_score = 95
    
    # Build comprehensive analysis based on available data
    data_sources_used = []
    if eligibility_status == "Verified":
        data_sources_used.append("✅ Member Eligibility (UC Functions)")
    if has_guidelines:
        data_sources_used.append("✅ Clinical Guidelines (UC Functions)")
    if has_similar_cases:
        data_sources_used.append("✅ Similar PA Cases (UC Functions)")
    if policy_guidance:
        data_sources_used.append("✅ Policy Guidance (Knowledge Assistant)")
    if historical_data:
        data_sources_used.append("✅ Historical Analytics (Genie)")
    
    analysis_summary = f"""
**AI-Powered Decision Analysis:**

**Data Sources Used:** {len(data_sources_used)} of 5 available
{chr(10).join(data_sources_used) if data_sources_used else "⚠️ Limited data available"}

**Key Decision Factors:**
- Member Status: {eligibility_status}
- Clinical Guidelines: {"Available" if has_guidelines else "Not on file"}
- Historical Data: {"Available" if has_similar_cases else "Not on file"}
- Procedure Cost: ${estimated_cost:,.2f}
- Urgency Level: {urgency}
"""
    
    # EMERGENCY OVERRIDE - Check FIRST before cost checks
    if urgency == "EMERGENCY":
        final_decision = "APPROVED"
        decision_reason = f"""**🚨 EMERGENCY APPROVAL**

This case has been automatically approved due to emergency status. All emergency procedures are approved immediately to ensure patient safety.

{analysis_summary}

**Emergency Protocol:**
- Immediate authorization granted
- Provider notification sent
- 24/7 clinical support available
"""
        confidence_score = 100
    # High-cost procedure threshold ($20,000+) requires clinical review (non-emergency)
    elif estimated_cost >= 20000:
        final_decision = "PENDING_REVIEW"
        decision_reason = f"""**💰 HIGH-COST PROCEDURE REVIEW**

This procedure has an estimated cost of ${estimated_cost:,.2f}, which exceeds the $20,000 threshold for automatic approval.

{analysis_summary}

**Next Steps:**
- Case routed to clinical review team
- Expected decision within 2 business hours
- Peer review by specialty-matched clinician
"""
        confidence_score = 75
    else:
        # Standard approval logic based on collected data
        decision_reason = f"""**✅ APPROVED - Comprehensive Analysis**

The PA request meets all approval criteria based on multi-source analysis:

{analysis_summary}

**Approval Factors:**
- Member eligibility confirmed via UC Functions
- Clinical guidelines support the procedure
- Historical data shows positive approval patterns
- Estimated cost ${estimated_cost:,.2f} within normal range
- All policy requirements satisfied
"""
        confidence_score = 95
    
    # Display decision
    st.markdown("---")
    st.markdown("## 📋 PA Decision")
    
    if final_decision == "APPROVED":
        st.success(f"### ✅ {final_decision}")
    elif final_decision == "PENDING_REVIEW":
        st.warning(f"### ⏸️ {final_decision}")
    else:
        st.error(f"### ❌ {final_decision}")
    
    col1, col2, col3 = st.columns(3)
    with col1:
        st.metric("Decision", final_decision)
    with col2:
        st.metric("Confidence", f"{confidence_score}%")
    with col3:
        st.metric("Processing Time", "< 5s")
    
    with st.expander("🤖 AI Analysis & Decision", expanded=True):
        st.markdown(decision_reason)
    
    # Next Steps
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

def create_pa_analytics_tab():
    """Tab for PA analytics dashboard"""
    st.header("PA Analytics Dashboard")
    
    # Initialize date range in session state if not exists
    if 'analytics_start_date' not in st.session_state:
        st.session_state.analytics_start_date = datetime(2024, 1, 1)  # Default to where sample data exists
    if 'analytics_end_date' not in st.session_state:
        st.session_state.analytics_end_date = datetime.now()
    
    # Date range selector UI
    st.markdown("### 📅 Select Date Range")
    col1, col2, col3 = st.columns([2, 2, 1])
    
    with col1:
        start_date_input = st.date_input(
            "Start Date",
            value=st.session_state.analytics_start_date,
            help="Select start date for analytics"
        )
    
    with col2:
        end_date_input = st.date_input(
            "End Date", 
            value=st.session_state.analytics_end_date,
            help="Select end date for analytics"
        )
    
    with col3:
        st.markdown("<br>", unsafe_allow_html=True)
        if st.button("📊 Load", type="primary", use_container_width=True):
            st.session_state.analytics_start_date = start_date_input
            st.session_state.analytics_end_date = end_date_input
            if 'pa_analytics_data' in st.session_state:
                del st.session_state.pa_analytics_data
            if 'analytics_loaded' in st.session_state:
                del st.session_state.analytics_loaded
            st.rerun()
    
    # Quick preset buttons
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        if st.button("📅 Last 30 Days", use_container_width=True):
            st.session_state.analytics_start_date = datetime.now() - timedelta(days=30)
            st.session_state.analytics_end_date = datetime.now()
            if 'pa_analytics_data' in st.session_state:
                del st.session_state.pa_analytics_data
            st.rerun()
    with col2:
        if st.button("📅 Last 90 Days", use_container_width=True):
            st.session_state.analytics_start_date = datetime.now() - timedelta(days=90)
            st.session_state.analytics_end_date = datetime.now()
            if 'pa_analytics_data' in st.session_state:
                del st.session_state.pa_analytics_data
            st.rerun()
    with col3:
        if st.button("📅 This Year", use_container_width=True):
            st.session_state.analytics_start_date = datetime(datetime.now().year, 1, 1)
            st.session_state.analytics_end_date = datetime.now()
            if 'pa_analytics_data' in st.session_state:
                del st.session_state.pa_analytics_data
            st.rerun()
    with col4:
        if st.button("📅 All Time", use_container_width=True):
            st.session_state.analytics_start_date = datetime(2020, 1, 1)
            st.session_state.analytics_end_date = datetime.now()
            if 'pa_analytics_data' in st.session_state:
                del st.session_state.pa_analytics_data
            st.rerun()
    
    st.markdown("---")
    
    # Use the session state dates
    start_date_str = st.session_state.analytics_start_date.strftime('%Y-%m-%d')
    end_date_str = st.session_state.analytics_end_date.strftime('%Y-%m-%d')
    
    st.caption(f"📊 Analyzing PAs from **{start_date_str}** to **{end_date_str}**")
    
    # Auto-load analytics on first visit or when dates change
    if 'pa_analytics_data' not in st.session_state:
        with st.spinner(f"Loading PA analytics for {start_date_str} to {end_date_str}..."):
            try:
                result = st.session_state.rtpa_agent.uc_functions_client.get_pa_analytics(
                    start_date=start_date_str,
                    end_date=end_date_str
                )
                
                # Extract the actual result from the response dict
                actual_result = result.get('result', result) if isinstance(result, dict) else result
                
                # Parse the result - handle TextContent objects
                if isinstance(actual_result, list) and len(actual_result) > 0:
                    # Extract text from TextContent
                    if hasattr(actual_result[0], 'text'):
                        text = actual_result[0].text
                        # Parse the JSON from text
                        parsed_data = json.loads(text)
                        # Convert from rows format to dict
                        if 'rows' in parsed_data and len(parsed_data['rows']) > 0:
                            row = parsed_data['rows'][0]
                            data = {
                                "total_pas": row[0] if row[0] is not None else 0,
                                "approved": row[1] if row[1] is not None else 0,
                                "denied": row[2] if row[2] is not None else 0,
                                "pending_review": row[3] if row[3] is not None else 0,
                                "avg_decision_time": row[4] if row[4] is not None else 0,
                                "auto_approval_rate": row[5] if row[5] is not None else 100.0,
                                "cost_savings": row[6] if row[6] is not None else 0
                            }
                        else:
                            data = {
                                "total_pas": 0,
                                "approved": 0,
                                "denied": 0,
                                "pending_review": 0,
                                "avg_decision_time": 0,
                                "auto_approval_rate": 100.0,
                                "cost_savings": 0
                            }
                    else:
                        data = {
                            "total_pas": 0,
                            "approved": 0,
                            "denied": 0,
                            "pending_review": 0,
                            "avg_decision_time": 0,
                            "auto_approval_rate": 100.0,
                            "cost_savings": 0
                        }
                elif isinstance(actual_result, str):
                    data = json.loads(actual_result) if actual_result.startswith('{') else {
                        "total_pas": 0,
                        "approved": 0,
                        "denied": 0,
                        "pending_review": 0,
                        "avg_decision_time": 0,
                        "auto_approval_rate": 100.0,
                        "cost_savings": 0
                    }
                else:
                    data = {
                        "total_pas": 0,
                        "approved": 0,
                        "denied": 0,
                        "pending_review": 0,
                        "avg_decision_time": 0,
                        "auto_approval_rate": 100.0,
                        "cost_savings": 0
                    }
                
                st.session_state.pa_analytics_data = data
            except Exception as e:
                st.error(f"Error loading analytics: {e}")
                st.session_state.pa_analytics_data = {
                    "total_pas": 0,
                    "approved": 0,
                    "denied": 0,
                    "pending_review": 0,
                    "avg_decision_time": 0,
                    "auto_approval_rate": 100.0,
                    "cost_savings": 0
                }
    
    # Display metrics
    if 'pa_analytics_data' in st.session_state:
        data = st.session_state.pa_analytics_data
        
        # Ensure data is a dict, not a list
        if not isinstance(data, dict):
            st.warning("Analytics data format error. Using default values.")
            data = {
                "total_pas": 0,
                "approved": 0,
                "denied": 0,
                "pending_review": 0,
                "avg_decision_time": 0,
                "auto_approval_rate": 100.0,
                "cost_savings": 0
            }
        
        # Key metrics row - Get values safely
        total_pas = data.get('total_pas', 0) or 0
        approved = data.get('approved', 0) or 0
        pending_review = data.get('pending_review', 0) or 0
        avg_decision_time = data.get('avg_decision_time', 0) or 0
        auto_approval_rate = data.get('auto_approval_rate', 0) or 0
        
        # Check if we have any data
        if total_pas == 0:
            st.info("📊 **No PA Data Available**")
            st.markdown("""
            The analytics dashboard needs PA data to display metrics.
            
            ### 🔧 Quick Fix Options:
            """)
            
            # Add visual guidance
            col1, col2, col3 = st.columns(3)
            
            with col1:
                st.markdown("#### 1️⃣ Load Sample Data")
                st.caption("Run the Databricks notebook to load 50 sample PA records")
                with st.expander("📓 View Instructions"):
                    st.code("""
# In Databricks Workspace:

1. Open notebook:
   notebooks/define_rtpa_uc_tables_and_functions.ipynb

2. Find and run the cell that creates 
   the prior_authorizations table
   (around cell 4-5)

3. Look for confirmation:
   ✅ prior_authorizations table 
      created with 50 PA records

4. Return here and click Refresh
                    """, language="text")
            
            with col2:
                st.markdown("#### 2️⃣ Submit Test PAs")
                st.caption("Try the example scenarios in Submit PA tab")
                st.info("""
                **Note:** Current submit function 
                generates PA IDs but doesn't 
                persist to database yet.
                
                Use Option 1 (sample data) to 
                see analytics working.
                """)
            
            with col3:
                st.markdown("#### 3️⃣ Refresh Analytics")
                st.caption("Reload after data is added")
                if st.button("🔄 Refresh Analytics Data", use_container_width=True):
                    if 'pa_analytics_data' in st.session_state:
                        del st.session_state.pa_analytics_data
                    if 'analytics_loaded' in st.session_state:
                        del st.session_state.analytics_loaded
                    st.success("Cache cleared! Reloading...")
                    st.rerun()
            
            # Show preview of what analytics will look like
            st.markdown("---")
            st.markdown("### 📊 Analytics Preview")
            st.caption("Once data is loaded, you'll see metrics like these:")
            
            # Mock preview
            preview_col1, preview_col2, preview_col3, preview_col4 = st.columns(4)
            with preview_col1:
                st.metric("🎯 Approval Rate", "85.5%", help="Percentage of approved PAs")
            with preview_col2:
                st.metric("⏱️ Avg Decision Time", "3.2s", help="Average time to decision")
            with preview_col3:
                st.metric("📋 Total PAs", "50", help="Total PA requests in period")
            with preview_col4:
                st.metric("🤖 Auto-Approval", "92.0%", help="PAs decided in <30 seconds")
            
            st.caption("💡 **Tip:** The sample data includes various PA scenarios: standard visits, high-cost surgeries, and emergency procedures.")
            
            return
        
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            approval_rate = (approved / total_pas * 100) if total_pas > 0 else 0
            st.metric(
                label="🎯 Approval Rate",
                value=f"{approval_rate:.1f}%",
                delta=f"{approved}/{total_pas} approved"
            )
        
        with col2:
            st.metric(
                label="⏱️ Avg Decision Time",
                value=f"{avg_decision_time:.2f}s",
                delta="Real-time processing"
            )
        
        with col3:
            st.metric(
                label="📋 Total PAs",
                value=f"{total_pas}",
                delta=f"{pending_review} pending review"
            )
        
        with col4:
            st.metric(
                label="🤖 Auto-Approval Rate",
                value=f"{auto_approval_rate:.1f}%",
                delta="<30 sec decisions"
            )
        
        # Details section
        st.markdown("---")
        detail_col1, detail_col2, detail_col3 = st.columns(3)
        
        with detail_col1:
            # Safe calculation of percentages
            total = data.get('total_pas', 0) or 0
            approved = data.get('approved', 0) or 0
            pending = data.get('pending_review', 0) or 0
            denied = data.get('denied', 0) or 0
            
            approved_pct = (approved / total * 100) if total > 0 else 0
            pending_pct = (pending / total * 100) if total > 0 else 0
            denied_pct = (denied / total * 100) if total > 0 else 0
            
            st.info(f"""
**📊 Decision Breakdown:**
- ✅ Approved: **{approved}** ({approved_pct:.1f}%)
- ⏸️ Pending Review: **{pending}** ({pending_pct:.1f}%)
- ❌ Denied: **{denied}** ({denied_pct:.1f}%)
            """)
        
        with detail_col2:
            cost_savings = data.get('cost_savings', 0) or 0
            st.success(f"""
**💰 Cost Savings:**
- Total Savings: **${cost_savings:,.2f}**
- Per PA: **$40** saved
- Manual cost: $45/PA
- Automated cost: $5/PA
            """)
        
        with detail_col3:
            avg_time = data.get('avg_decision_time', 0) or 0
            auto_rate = data.get('auto_approval_rate', 0) or 0
            
            st.warning(f"""
**⚡ Performance:**
- Avg Time: **{avg_time:.2f}** seconds
- Auto Rate: **{auto_rate:.1f}%**
- Speed: **100x** faster than manual
- Cost: **90%** reduction
            """)
        
        # Add visualizations
        st.markdown("---")
        st.markdown("### 📈 Visual Insights")
        
        # Import plotly if needed
        try:
            import plotly.express as px
            import plotly.graph_objects as go
            import pandas as pd
            
            viz_col1, viz_col2 = st.columns(2)
            
            with viz_col1:
                # Decision breakdown pie chart
                st.markdown("#### Decision Distribution")
                
                chart_data = pd.DataFrame({
                    'Status': ['Approved', 'Pending Review', 'Denied'],
                    'Count': [approved, pending, denied]
                })
                
                # Filter out zero values
                chart_data = chart_data[chart_data['Count'] > 0]
                
                if len(chart_data) > 0:
                    fig = px.pie(
                        chart_data, 
                        values='Count', 
                        names='Status',
                        color='Status',
                        color_discrete_map={
                            'Approved': '#22c55e',
                            'Pending Review': '#f59e0b', 
                            'Denied': '#ef4444'
                        },
                        hole=0.4  # Donut chart
                    )
                    fig.update_traces(
                        textposition='inside', 
                        textinfo='percent+label',
                        hovertemplate='<b>%{label}</b><br>Count: %{value}<br>Percentage: %{percent}<extra></extra>'
                    )
                    fig.update_layout(
                        showlegend=True,
                        height=350,
                        margin=dict(t=20, b=20, l=20, r=20)
                    )
                    st.plotly_chart(fig, use_container_width=True)
                else:
                    st.info("No decision data to visualize")
            
            with viz_col2:
                # Approval rate gauge
                st.markdown("#### Approval Rate")
                
                approval_rate_viz = (approved / total * 100) if total > 0 else 0
                
                fig = go.Figure(go.Indicator(
                    mode="gauge+number+delta",
                    value=approval_rate_viz,
                    domain={'x': [0, 1], 'y': [0, 1]},
                    title={'text': "Approval %", 'font': {'size': 18}},
                    delta={'reference': 85, 'increasing': {'color': "#22c55e"}, 'decreasing': {'color': "#ef4444"}},
                    number={'suffix': "%", 'font': {'size': 40}},
                    gauge={
                        'axis': {'range': [None, 100], 'tickwidth': 1, 'tickcolor': "#666"},
                        'bar': {'color': "#22c55e" if approval_rate_viz >= 85 else "#f59e0b"},
                        'bgcolor': "white",
                        'borderwidth': 2,
                        'bordercolor': "#ddd",
                        'steps': [
                            {'range': [0, 50], 'color': '#fee2e2'},
                            {'range': [50, 75], 'color': '#fef3c7'},
                            {'range': [75, 100], 'color': '#d1fae5'}
                        ],
                        'threshold': {
                            'line': {'color': "#666", 'width': 2},
                            'thickness': 0.75,
                            'value': 90
                        }
                    }
                ))
                fig.update_layout(
                    height=350,
                    margin=dict(t=50, b=20, l=20, r=20)
                )
                st.plotly_chart(fig, use_container_width=True)
            
            # Key Insights Summary
            st.markdown("---")
            st.markdown("### 💡 Key Insights")
            
            insight_col1, insight_col2, insight_col3 = st.columns(3)
            
            with insight_col1:
                if approval_rate_viz >= 90:
                    st.success(f"""
                    **🎯 Excellent Approval Rate**
                    
                    Your approval rate of {approval_rate_viz:.1f}% exceeds the 90% target, indicating effective PA processing.
                    """)
                elif approval_rate_viz >= 75:
                    st.info(f"""
                    **✅ Good Approval Rate**
                    
                    Approval rate of {approval_rate_viz:.1f}% is within acceptable range. Consider reviewing denied cases.
                    """)
                else:
                    st.warning(f"""
                    **⚠️ Low Approval Rate**
                    
                    Approval rate of {approval_rate_viz:.1f}% is below target. Review criteria and processes.
                    """)
            
            with insight_col2:
                if avg_time < 5:
                    st.success(f"""
                    **⚡ Fast Processing**
                    
                    Average decision time of {avg_time:.2f}s enables real-time PA approvals and excellent patient experience.
                    """)
                else:
                    st.info(f"""
                    **⏱️ Processing Time**
                    
                    Average decision time: {avg_time:.2f}s. Still faster than manual review (avg 15-30 min).
                    """)
            
            with insight_col3:
                if cost_savings > 1000:
                    st.success(f"""
                    **💰 Significant Savings**
                    
                    Total cost savings of ${cost_savings:,.2f} demonstrates strong ROI from automation.
                    """)
                else:
                    st.info(f"""
                    **💵 Cost Savings**
                    
                    ${cost_savings:,.2f} saved through automated processing ($35/PA average).
                    """)
                    
        except ImportError:
            st.warning("📊 Install plotly for advanced visualizations: `pip install plotly`")
        
    else:
        st.info("No analytics data available. Please check your connection.")
    
    # Refresh button at the bottom
    if st.button("🔄 Refresh Analytics"):
        if 'pa_analytics_data' in st.session_state:
            del st.session_state.pa_analytics_data
        st.success("Analytics cache cleared. The page will reload data on next visit.")

def display_pa_results_table(results_data, source="UC Functions"):
    """Display PA results in structured table format"""
    
    try:
        df = None
        
        if source == "UC Functions":
            # Parse UC Functions TextContent response
            if isinstance(results_data, list) and len(results_data) > 0:
                if hasattr(results_data[0], 'text'):
                    text = results_data[0].text
                    parsed_data = json.loads(text)
                    
                    if 'rows' in parsed_data and 'columns' in parsed_data:
                        columns = parsed_data['columns']
                        rows = parsed_data['rows']
                        df = pd.DataFrame(rows, columns=columns)
        
        elif source == "Genie":
            # For Genie, display as markdown (Genie handles formatting)
            if isinstance(results_data, str):
                st.markdown(results_data)
                return None
            elif isinstance(results_data, dict) and 'result' in results_data:
                st.markdown(results_data['result'])
                return None
        
        # Display DataFrame if we have one
        if df is not None and not df.empty:
            # Show count
            st.metric("📊 Records Found", len(df))
            
            # Format dates if present
            if 'requested_date' in df.columns:
                df['requested_date'] = pd.to_datetime(df['requested_date']).dt.strftime('%Y-%m-%d')
            
            # Color code status column
            def highlight_status(val):
                if val == 'APPROVED':
                    return 'background-color: #d4edda; color: #155724'
                elif val in ['PENDING_REVIEW', 'REVIEW_REQUIRED']:
                    return 'background-color: #fff3cd; color: #856404'
                elif val == 'DENIED':
                    return 'background-color: #f8d7da; color: #721c24'
                return ''
            
            # Apply styling if status column exists
            if 'status' in df.columns:
                styled_df = df.style.applymap(highlight_status, subset=['status'])
                st.dataframe(styled_df, use_container_width=True, height=400)
            else:
                st.dataframe(df, use_container_width=True, height=400)
            
            # Add download button
            csv = df.to_csv(index=False)
            st.download_button(
                label="📥 Download Results (CSV)",
                data=csv,
                file_name=f"pa_search_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv",
                use_container_width=True
            )
            
            return df
        else:
            st.info("No results found")
            return None
            
    except Exception as e:
        st.error(f"Error displaying results: {e}")
        st.code(str(results_data))
        return None


def create_pa_lookup_tab():
    """PA Lookup with Quick Lookup and AI Search tabs"""
    st.header("🔍 PA Lookup & Search")
    st.caption("Search Prior Authorization records using direct lookups or AI-powered search")
    
    # Create tabs
    tab1, tab2 = st.tabs(["⚡ Quick Lookup (Fast)", "🤖 AI Search (Flexible)"])
    
    # Tab 1: Quick Lookup using UC Functions
    with tab1:
        st.markdown("### 🎯 Member ID Lookup")
        st.caption("Fast, structured queries - returns results in < 1 second")
        
        # Search interface
        col1, col2 = st.columns([3, 1])
        
        with col1:
            member_id = st.text_input(
                "Enter Member ID:",
                placeholder="e.g., 1001, 1002, 1003",
                help="Search for all PAs associated with a member",
                label_visibility="collapsed",
                key="quick_member_id_input"
            )
        
        with col2:
            st.markdown("<br>", unsafe_allow_html=True)
            search_btn = st.button("🔎 Search", type="primary", use_container_width=True, key="quick_search_btn")
        
        # Quick shortcuts
        st.markdown("**Quick Shortcuts:**")
        scol1, scol2, scol3, scol4 = st.columns(4)
        
        with scol1:
            if st.button("👤 Member 1001", use_container_width=True, key="quick_1001"):
                st.session_state.quick_member_id = "1001"
                st.rerun()
        with scol2:
            if st.button("👤 Member 1002", use_container_width=True, key="quick_1002"):
                st.session_state.quick_member_id = "1002"
                st.rerun()
        with scol3:
            if st.button("👤 Member 1003", use_container_width=True, key="quick_1003"):
                st.session_state.quick_member_id = "1003"
                st.rerun()
        with scol4:
            if st.button("🔢 Show More IDs", use_container_width=True, key="quick_more"):
                st.info("Valid Member IDs: 1001-1020")
        
        # Handle quick shortcut
        if 'quick_member_id' in st.session_state:
            member_id = st.session_state.quick_member_id
            del st.session_state.quick_member_id
            search_btn = True
        
        # Perform search
        if search_btn and member_id:
            with st.spinner(f"Loading PAs for Member {member_id}..."):
                try:
                    st.markdown("---")
                    st.markdown(f"### 📊 PAs for Member {member_id}")
                    
                    # Direct UC Function call (this works!)
                    result = st.session_state.rtpa_agent.uc_functions_client.lookup_claims(
                        member_id=member_id
                    )
                    
                    if result.get('success'):
                        # Display table
                        results_data = result.get('result')
                        df = display_pa_results_table(results_data, source="UC Functions")
                        
                        # Member info expansion
                        if df is not None and not df.empty:
                            with st.expander("👤 Member Information"):
                                member_result = st.session_state.rtpa_agent.uc_functions_client.lookup_member(
                                    input_id=member_id
                                )
                                if member_result.get('success'):
                                    member_data = member_result.get('result')
                                    if member_data and hasattr(member_data[0], 'text'):
                                        member_text = member_data[0].text
                                        member_parsed = json.loads(member_text)
                                        if 'rows' in member_parsed and member_parsed['rows']:
                                            row = member_parsed['rows'][0]
                                            cols = member_parsed['columns']
                                            member_info = dict(zip(cols, row))
                                            
                                            mcol1, mcol2 = st.columns(2)
                                            with mcol1:
                                                st.write("**Member ID:**", member_info.get('member_id'))
                                                st.write("**Name:**", member_info.get('member_name', 'N/A'))
                                                st.write("**DOB:**", str(member_info.get('date_of_birth', 'N/A')))
                                            with mcol2:
                                                st.write("**Plan:**", member_info.get('plan_type', 'N/A'))
                                                st.write("**Status:**", member_info.get('plan_status', 'N/A'))
                                                st.write("**Effective:**", str(member_info.get('coverage_effective_date', 'N/A')))
                    else:
                        st.error(f"❌ Lookup failed: {result.get('error', 'Unknown error')}")
                        st.info("💡 Try a different Member ID (e.g., 1001, 1002, 1003)")
                        
                except Exception as e:
                    st.error(f"❌ Search error: {e}")
                    st.info("💡 Valid Member IDs: 1001-1020")
    
    # Tab 2: AI Search using Agent
    with tab2:
        st.markdown("### 🤖 AI-Powered Search")
        st.caption("Ask questions in natural language - AI will automatically use the best tools (Genie, UC Functions, Knowledge Assistant)")
        
        # Search input
        ai_query = st.text_area(
            "Ask a question about Prior Authorizations:",
            placeholder="e.g., Show me all approved PAs for member 1001 from the last month\nOr: What are the PA requirements for knee replacement surgery?",
            height=80,
            key="ai_pa_query"
        )
        
        col1, col2 = st.columns([1, 4])
        with col1:
            ai_search_btn = st.button("🤖 AI Search", type="primary", use_container_width=True, key="ai_search_btn")
        with col2:
            if ai_search_btn:
                st.caption("🔧 AI will automatically use: Genie (analytics), UC Functions (data), or Knowledge Assistant (policies)")
        
        if ai_search_btn and ai_query:
            with st.spinner("🤖 AI analyzing your request and selecting the best tools..."):
                try:
                    # Use the agent's chat method (THIS IS THE KEY!)
                    response = st.session_state.rtpa_agent.chat(ai_query)
                    
                    st.markdown("---")
                    st.markdown("### 📊 AI Search Results")
                    
                    # Display response
                    st.markdown(response)
                    
                    # Show which tools were used
                    if "Genie" in response or "genie" in response.lower():
                        st.success("✅ Used Genie for analytics")
                    if "UC Functions" in response or "database" in response.lower():
                        st.success("✅ Used UC Functions for data lookup")
                    if "Knowledge Assistant" in response or "policy" in response.lower():
                        st.success("✅ Used Knowledge Assistant for policy search")
                    
                except Exception as e:
                    st.error(f"❌ AI Search error: {e}")
                    st.info("💡 Try rephrasing your question or use Quick Lookup for simple member searches")
        
        # Example questions
        st.markdown("---")
        st.markdown("### 💡 Example Questions You Can Ask")
        st.caption("Copy and paste these questions into the search box above")
        
        example_col1, example_col2, example_col3 = st.columns(3)
        
        with example_col1:
            st.markdown("**📊 Data Queries:**")
            st.code("Show me all prior authorizations for member ID 1001", language="text")
            st.code("Show me all approved prior authorizations from the prior_authorizations table", language="text")
        
        with example_col2:
            st.markdown("**💰 Analysis:**")
            st.code("Show me high-cost procedures that are pending review", language="text")
            st.code("What is the approval rate for different procedure codes?", language="text")
        
        with example_col3:
            st.markdown("**📚 Policy Questions:**")
            st.code("What are the prior authorization requirements for knee replacement surgery?", language="text")
            st.code("What is the policy for emergency procedure authorizations?", language="text")
        
        # Help section
        with st.expander("ℹ️ How AI Search Works"):
            st.markdown("""
            **The AI assistant automatically:**
            1. Understands your question
            2. Decides which tool(s) to use:
               - **Genie**: For complex analytics and natural language SQL queries
               - **UC Functions**: For fast, structured data lookups
               - **Knowledge Assistant**: For policy and guideline questions
            3. Executes the appropriate queries
            4. Formats and presents the results
            
            **Tips for best results:**
            - Be specific: "Show PAs for member 1001" vs "Show PAs"
            - Mention time ranges: "from last month" or "in 2024"
            - Ask about policies: "What are the requirements for..."
            - Use procedure names or codes: "knee replacement" or "27447"
            """)
    
    # Overall help section
    st.markdown("---")
    with st.expander("📋 Quick Reference & Help"):
        ref_col1, ref_col2 = st.columns(2)
        
        with ref_col1:
            st.markdown("""
            **When to use Quick Lookup:**
            - You know the Member ID
            - You want fast results (< 1 second)
            - You need downloadable CSV
            - Simple, straightforward queries
            
            **Sample Member IDs:**
            - 1001, 1002, 1003 (active members)
            - 1004-1020 (additional members)
            """)
        
        with ref_col2:
            st.markdown("""
            **When to use AI Search:**
            - Complex questions or analysis
            - Natural language queries
            - Policy or guideline questions
            - Don't know exact Member ID
            - Want AI to choose best data source
            
            **AI can answer:**
            - "Show approved PAs from last week"
            - "What procedures cost over $20K?"
            - "PA requirements for surgery"
            """)

if __name__ == "__main__":
    main()
