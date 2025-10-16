"""
Enhanced Healthcare Payor AI System with Managed MCP Servers
Integrates Genie and Unity Catalog Functions via managed MCP servers
"""

# =============================================================================
# CONFIGURATION - Import from config.py
# =============================================================================

from config import (
    CATALOG_NAME, 
    SCHEMA_NAME, 
    DATABRICKS_PROFILE, 
    WORKSPACE_HOSTNAME, 
    GENIE_SPACE_ID,
    KNOWLEDGE_ASSISTANT_ENDPOINT_ID,
    AI_MODEL_NAME,
    validate_config
)

# Validate configuration on startup
validate_config()

# =============================================================================

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime, timedelta
import json
import os
from typing import Dict, List, Any

# Import MAS client (replaces individual MCP clients)
from mcp_mas_client import get_mas_client

# Databricks imports
from databricks.sdk import WorkspaceClient

class EnhancedHealthcarePayorAgentMCP:
    """Enhanced Healthcare Payor Agent using Multiagent Orchestrator (MAS)"""
    
    def __init__(self):
        self.workspace_client = None
        self.mas_client = None
        self.memory = []
        self._setup_clients()
    
    def _setup_clients(self):
        """Setup MAS client"""
        try:
            # Initialize workspace client
            if DATABRICKS_PROFILE == "auto-detect":
                # In cloud environments, let the SDK auto-detect the profile
                self.workspace_client = WorkspaceClient()
            else:
                self.workspace_client = WorkspaceClient(profile=DATABRICKS_PROFILE)
            
            # Initialize MAS client (replaces individual MCP clients)
            self.mas_client = get_mas_client()
            
        except Exception as e:
            st.error(f"❌ Failed to setup MAS client: {e}")
            st.stop()
    
    
    def _clean_response_content(self, content: str) -> str:
        """Clean up response content to remove technical clutter"""
        import re
        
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
        """Enhanced chat using MAS orchestrator"""
        try:
            if not self.mas_client:
                return "MAS client not initialized"
            
            # Build conversation history for MAS
            conversation_history = []
            
            # Add last 10 messages from memory for context
            for msg in self.memory[-10:]:
                if isinstance(msg, dict) and "role" in msg and "content" in msg:
                    conversation_history.append({
                        "role": msg["role"],
                        "content": msg["content"]
                    })
            
            # Query MAS with conversation history
            result = self.mas_client.query_mas(user_input, conversation_history)
            
            if result["success"]:
                response_text = result["result"]
                
                # Clean up the response to remove technical clutter
                response_text = self._clean_response_content(response_text)
                
                # Add to memory
                self.memory.append({"role": "user", "content": user_input})
                self.memory.append({"role": "assistant", "content": response_text})
                
                return response_text
            else:
                error_message = f"I apologize, but I encountered an error: {result.get('error', 'Unknown error')}. Please try rephrasing your question."
                
                # Add to memory
                self.memory.append({"role": "user", "content": user_input})
                self.memory.append({"role": "assistant", "content": error_message})
                
                return error_message
                
        except Exception as e:
            return f"I apologize, but I encountered an error: {str(e)}. Please try rephrasing your question."

def create_mcp_status_dashboard():
    """Create MAS status dashboard"""
    # Only show status if agent is already initialized
    if 'agent_mcp' not in st.session_state:
        st.info("🔄 Initializing MAS connection...")
        return
    
    agent = st.session_state.agent_mcp
    
    st.markdown("#### Multiagent Orchestrator (MAS)")
    try:
        mas_health = agent.mas_client.get_health_status()
        if mas_health["status"] == "healthy":
            st.success(f"✅ Connected")
            st.caption(f"Endpoint: {mas_health.get('endpoint', 'N/A')}")
            st.caption(f"Model: {mas_health.get('model', 'N/A')}")
            st.caption("Tools: Genie, UC Functions, Knowledge Assistant")
        else:
            st.error(f"❌ {mas_health.get('error', 'Unknown error')}")
            st.caption(f"Endpoint: {mas_health.get('endpoint', 'N/A')}")
    except Exception as e:
        st.error(f"❌ Error: {str(e)[:100]}")

def main():
    """Main Streamlit application"""
    st.set_page_config(
        page_title="Healthcare Payor AI System - MAS",
        page_icon="🏥",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    
    st.title("🏥 Enhanced Healthcare Payor AI System")
    st.subheader("Powered by Multiagent Orchestrator (MAS)")
    
    # Add navigation info
    st.info("💡 **New!** Check out the **Prior Authorization** page in the sidebar for comprehensive RTPA features including search, analytics, guidelines, and data lookup!")
    
    # Initialize agent FIRST (before sidebar to avoid blocking)
    if 'agent_mcp' not in st.session_state:
        with st.spinner("🔄 Initializing MAS-powered AI agent..."):
            st.session_state.agent_mcp = EnhancedHealthcarePayorAgentMCP()
    
    # Sidebar
    with st.sidebar:
        st.header("🔧 System Status")
        create_mcp_status_dashboard()
        
        st.header("🎯 Available Tools")
        st.markdown("""
        **MAS Orchestrator provides:**
        
        **Genie (Analytics):**
        - Natural language data queries
        - Advanced analytics
        - Structured data insights
        
        **UC Functions (Data):**
        - Member lookup
        - Claims lookup  
        - Provider lookup
        
        **Knowledge Assistant (Policies):**
        - Document analysis
        - Policy and guideline search
        - Complaint analysis
        - Billing code lookup
        
        *MAS automatically selects the best tool(s) for each query*
        """)
    
    # Main content
    tab1, tab2 = st.tabs(["💬 Chat Assistant", "📊 Analytics"])
    
    with tab1:
        st.header("AI Assistant with MCP Integration")
        
        # Example questions - Always visible above the search bar
        with st.expander("💡 Example Questions - Copy and paste to get started", expanded=False):
            ex_col1, ex_col2, ex_col3 = st.columns(3)
            
            with ex_col1:
                st.markdown("**👥 Member Queries:**")
                st.code("Show me information for member 1001", language="text")
                st.code("What is the coverage status for member 1002?", language="text")
            
            with ex_col2:
                st.markdown("**📋 Claims Queries:**")
                st.code("Show me recent claims for member 1001", language="text")
                st.code("What claims are pending approval?", language="text")
            
            with ex_col3:
                st.markdown("**📊 Analytics Queries:**")
                st.code("What is the claim approval rate?", language="text")
                st.code("Show me claim trends from the last month", language="text")
        
        # Chat interface using a form
        with st.form(key="chat_form", clear_on_submit=True):
            user_input = st.text_input(
                "💬 Ask me anything about healthcare, benefits, or claims...",
                key="chat_input_form",
                placeholder="Type your question here and press Enter..."
            )
            submit_button = st.form_submit_button("Send", use_container_width=True)
        
        # Process new question
        if submit_button and user_input and user_input.strip():
            # Add user message to chat history
            st.session_state.messages.append({"role": "user", "content": user_input})
            
            # Get AI response
            with st.spinner("🤔 Thinking..."):
                response = st.session_state.agent_mcp.chat(user_input)
            
            # Add AI response to chat history
            st.session_state.messages.append({"role": "assistant", "content": response})
            
            # Force rerun to show new response
            st.rerun()
        
        st.divider()
        
        # Display chat history in REVERSE order (newest first)
        if st.session_state.messages:
            for message in reversed(st.session_state.messages):
                with st.chat_message(message["role"]):
                    st.write(message["content"])
        else:
            st.info("👋 Start by asking a question above!")
    
    with tab2:
        st.header("📊 Analytics Dashboard")
        st.info("Analytics powered by MAS orchestrator with Genie for real-time data insights")
        
        # Sample analytics (in production, this would use Genie MCP)
        col1, col2, col3, col4 = st.columns(4)
        
        with col1:
            st.metric("Total Members", "1,234", "12%")
        with col2:
            st.metric("Active Claims", "567", "8%")
        with col3:
            st.metric("Providers", "89", "3%")
        with col4:
            st.metric("Satisfaction", "94%", "2%")
    

if __name__ == "__main__":
    # Initialize session state
    if 'messages' not in st.session_state:
        st.session_state.messages = []
    
    main()
