"""
MCP Tools Demo - Databricks Notebook Script
============================================

This script demonstrates how to call the same MCP servers (Genie, Knowledge Assistant, UC Functions)
from a Databricks notebook. You can copy-paste sections into notebook cells or import this module.

To use in Databricks notebook:
1. Upload this file to DBFS or Workspace
2. Import functions: from mcp_tools_notebook_demo import *
3. Or copy-paste sections into cells

"""

# ============================================================================
# SECTION 1: Setup and Imports
# ============================================================================

def install_dependencies():
    """Install required packages"""
    import subprocess
    import sys
    
    packages = ["databricks-mcp"]
    for package in packages:
        subprocess.check_call([sys.executable, "-m", "pip", "install", package, "--quiet"])
    print("✅ Dependencies installed")

# Uncomment to install in notebook:
# install_dependencies()
# dbutils.library.restartPython()

import json
import asyncio
from databricks.sdk import WorkspaceClient
from databricks_mcp import DatabricksMCPClient
from databricks.sdk.service.serving import QueryKnowledgeAssistantRequest

# Fix for Jupyter notebooks - allow nested event loops
try:
    import nest_asyncio
    nest_asyncio.apply()
except ImportError:
    print("⚠️  Warning: nest_asyncio not installed. Install it for Jupyter compatibility:")
    print("    pip install nest-asyncio")

# ============================================================================
# SECTION 2: Configuration
# ============================================================================

# Configuration class to hold all settings
class MCPConfig:
    """Configuration for MCP tools"""
    
    # Update these with your values
    CATALOG_NAME = "rtpa_catalog"
    SCHEMA_NAME = "payor_pa"
    GENIE_SPACE_ID = "01f0a247b824121899e24bfabd8ab29e"
    KNOWLEDGE_ASSISTANT_ENDPOINT_ID = "ka-497662ab-endpoint"
    WORKSPACE_HOSTNAME = "adb-984752964297111.11.azuredatabricks.net"
    AI_MODEL_NAME = "databricks-meta-llama-3-1-70b-instruct"
    
    @classmethod
    def print_config(cls):
        """Print current configuration"""
        print("📍 Configuration:")
        print(f"  Catalog: {cls.CATALOG_NAME}")
        print(f"  Schema: {cls.SCHEMA_NAME}")
        print(f"  Genie Space: {cls.GENIE_SPACE_ID}")
        print(f"  Knowledge Assistant: {cls.KNOWLEDGE_ASSISTANT_ENDPOINT_ID}")
        print(f"  AI Model: {cls.AI_MODEL_NAME}")

# ============================================================================
# SECTION 3: Genie MCP Client
# ============================================================================

class GenieMCPClient:
    """Client for Genie MCP server"""
    
    def __init__(self, workspace_client=None):
        """Initialize Genie MCP client"""
        self.w = workspace_client or WorkspaceClient()
        self.mcp_url = f"https://{MCPConfig.WORKSPACE_HOSTNAME}/api/2.0/mcp/genie/{MCPConfig.GENIE_SPACE_ID}"
        
        self.client = DatabricksMCPClient(
            server_url=self.mcp_url,
            workspace_client=self.w
        )
        
        self.tools = self.client.list_tools()
        print(f"✅ Genie MCP client initialized")
        print(f"📍 URL: {self.mcp_url}")
        print(f"🔧 Available tools: {len(self.tools)}")
    
    def list_tools(self):
        """List available Genie tools"""
        print(f"\n🔧 Genie Tools ({len(self.tools)}):")
        for tool in self.tools:
            print(f"  - {tool['name']}: {tool['description']}")
        return self.tools
    
    def query(self, question: str):
        """Query Genie with a natural language question"""
        try:
            # Use the first (typically only) Genie tool
            if not self.tools:
                return "Error: No Genie tools available"
            
            genie_tool = self.tools[0]
            
            result = self.client.call_tool(
                tool_name=genie_tool['name'],
                arguments={"query": question}
            )
            
            return result
        except Exception as e:
            return f"Error: {str(e)}"
    
    def test_queries(self):
        """Run test queries"""
        print("\n📊 Testing Genie Analytics:\n")
        
        test_queries = [
            "What is the overall PA approval rate?",
            "What is the average decision time for PAs?",
            "How many PAs were submitted in total?",
            "Show me the top 5 procedures by PA count"
        ]
        
        results = []
        for query in test_queries:
            print(f"❓ Question: {query}")
            result = self.query(query)
            print(f"✅ Answer: {result}\n")
            results.append({"query": query, "result": result})
        
        return results

# ============================================================================
# SECTION 4: Knowledge Assistant Client
# ============================================================================

class KnowledgeAssistantClient:
    """Client for Knowledge Assistant"""
    
    def __init__(self, workspace_client=None):
        """Initialize Knowledge Assistant client"""
        self.w = workspace_client or WorkspaceClient()
        self.endpoint_id = MCPConfig.KNOWLEDGE_ASSISTANT_ENDPOINT_ID
        print(f"✅ Knowledge Assistant client initialized")
        print(f"📍 Endpoint: {self.endpoint_id}")
    
    def query(self, question: str, max_results: int = 5):
        """Query Knowledge Assistant for clinical guidelines"""
        try:
            response = self.w.knowledge_assistant.query(
                endpoint_id=self.endpoint_id,
                query=question,
                num_results=max_results
            )
            
            # Format the response
            if response and response.results:
                formatted_results = []
                for result in response.results:
                    formatted_results.append({
                        "content": result.content,
                        "source": result.source if hasattr(result, 'source') else "Unknown",
                        "score": result.score if hasattr(result, 'score') else None
                    })
                return formatted_results
            else:
                return {"message": "No results found"}
        except Exception as e:
            return {"error": str(e)}
    
    def test_queries(self):
        """Run test queries"""
        print("\n📚 Testing Knowledge Assistant:\n")
        
        test_queries = [
            "What are the clinical guidelines for MRI knee procedures?",
            "What is the turnaround time for urgent PAs?",
            "What services do not require prior authorization?",
            "What is the appeal process for denied PAs?"
        ]
        
        results = []
        for query in test_queries:
            print(f"❓ Question: {query}")
            result = self.query(query)
            
            if isinstance(result, list):
                print(f"✅ Found {len(result)} results:")
                for i, r in enumerate(result[:2], 1):  # Show top 2
                    print(f"\n  Result {i}:")
                    content = r['content'][:300] + "..." if len(r['content']) > 300 else r['content']
                    print(f"  Content: {content}")
                    print(f"  Source: {r['source']}")
            else:
                print(f"✅ Result: {result}")
            
            print("\n" + "="*80 + "\n")
            results.append({"query": query, "result": result})
        
        return results

# ============================================================================
# SECTION 5: UC Functions MCP Client
# ============================================================================

class UCFunctionsMCPClient:
    """Client for Unity Catalog Functions via MCP"""
    
    def __init__(self, workspace_client=None):
        """Initialize UC Functions MCP client"""
        self.w = workspace_client or WorkspaceClient()
        self.mcp_url = f"https://{MCPConfig.WORKSPACE_HOSTNAME}/api/2.0/mcp/functions/{MCPConfig.CATALOG_NAME}/{MCPConfig.SCHEMA_NAME}"
        
        self.client = DatabricksMCPClient(
            server_url=self.mcp_url,
            workspace_client=self.w
        )
        
        self.tools = self.client.list_tools()
        print(f"✅ UC Functions MCP client initialized")
        print(f"📍 URL: {self.mcp_url}")
        print(f"🔧 Available functions: {len(self.tools)}")
    
    def list_tools(self):
        """List available UC Functions"""
        print(f"\n🔧 UC Functions ({len(self.tools)}):")
        for tool in self.tools:
            print(f"  - {tool['name']}: {tool['description']}")
        return self.tools
    
    def lookup_member(self, member_id: str):
        """Look up member by ID"""
        try:
            result = self.client.call_tool(
                tool_name="uc_functions__get_member_info",
                arguments={"member_id": member_id}
            )
            return result
        except Exception as e:
            return {"error": str(e)}
    
    def lookup_provider(self, provider_id: str):
        """Look up provider by ID"""
        try:
            result = self.client.call_tool(
                tool_name="uc_functions__get_provider_info",
                arguments={"provider_id": provider_id}
            )
            return result
        except Exception as e:
            return {"error": str(e)}
    
    def lookup_pa(self, pa_id: str):
        """Look up PA by ID"""
        try:
            result = self.client.call_tool(
                tool_name="uc_functions__get_pa_details",
                arguments={"pa_id": pa_id}
            )
            return result
        except Exception as e:
            return {"error": str(e)}
    
    def test_lookups(self):
        """Run test lookups"""
        print("\n🔎 Testing UC Functions:\n")
        
        # Test member lookup
        print("👤 Testing Member Lookup:")
        member_result = self.lookup_member("1001")
        print(json.dumps(member_result, indent=2))
        print()
        
        # Test provider lookup
        print("🏥 Testing Provider Lookup:")
        provider_result = self.lookup_provider("PROV-123")
        print(json.dumps(provider_result, indent=2))
        print()
        
        # Test PA lookup
        print("📋 Testing PA Lookup:")
        pa_result = self.lookup_pa("PA-001")
        print(json.dumps(pa_result, indent=2))
        print()
        
        return {
            "member": member_result,
            "provider": provider_result,
            "pa": pa_result
        }

# ============================================================================
# SECTION 6: Combined PA Processing
# ============================================================================

class PAProcessor:
    """Process PA requests using all MCP tools"""
    
    def __init__(self):
        """Initialize all MCP clients"""
        self.w = WorkspaceClient()
        self.genie = GenieMCPClient(self.w)
        self.knowledge = KnowledgeAssistantClient(self.w)
        self.uc_functions = UCFunctionsMCPClient(self.w)
        self.llm_client = self.w.serving_endpoints.get_open_ai_client()
        print("\n✅ PA Processor initialized with all MCP tools\n")
    
    def process_pa_request(self, member_id: str, provider_id: str, procedure_code: str, clinical_notes: str):
        """
        Process a PA request using all MCP tools:
        1. Look up member (UC Functions)
        2. Look up provider (UC Functions)
        3. Get clinical guidelines (Knowledge Assistant)
        4. Analyze similar PAs (Genie)
        5. Make recommendation
        """
        
        print("="*80)
        print("🏥 PROCESSING PA REQUEST")
        print("="*80)
        
        results = {}
        
        # Step 1: Look up member
        print("\n👤 Step 1: Looking up member...")
        results['member'] = self.uc_functions.lookup_member(member_id)
        print(json.dumps(results['member'], indent=2))
        
        # Step 2: Look up provider
        print("\n🏥 Step 2: Looking up provider...")
        results['provider'] = self.uc_functions.lookup_provider(provider_id)
        print(json.dumps(results['provider'], indent=2))
        
        # Step 3: Get clinical guidelines
        print("\n📚 Step 3: Checking clinical guidelines...")
        guidelines_query = f"What are the clinical guidelines for procedure code {procedure_code}?"
        results['guidelines'] = self.knowledge.query(guidelines_query)
        if isinstance(results['guidelines'], list) and results['guidelines']:
            print(f"Found {len(results['guidelines'])} guideline results")
            print(results['guidelines'][0]['content'][:500])  # First 500 chars
        else:
            print(results['guidelines'])
        
        # Step 4: Analyze similar PAs
        print("\n📊 Step 4: Analyzing similar PAs...")
        analytics_query = f"How many PAs for procedure code {procedure_code} were approved vs denied?"
        results['analytics'] = self.genie.query(analytics_query)
        print(results['analytics'])
        
        # Summary
        print("\n" + "="*80)
        print("✅ PA REQUEST ANALYSIS COMPLETE")
        print("="*80)
        print(f"\nMember: {member_id}")
        print(f"Provider: {provider_id}")
        print(f"Procedure: {procedure_code}")
        print(f"Clinical Notes: {clinical_notes}")
        
        return results
    
    def make_ai_decision(self, member_id: str, provider_id: str, procedure_code: str, clinical_notes: str):
        """
        Use LLM with MCP tools to make an intelligent PA decision
        """
        
        # Gather information from all tools
        member_info = self.uc_functions.lookup_member(member_id)
        provider_info = self.uc_functions.lookup_provider(provider_id)
        guidelines = self.knowledge.query(f"Clinical guidelines for procedure {procedure_code}")
        analytics = self.genie.query(f"Approval rate for procedure {procedure_code}")
        
        # Prepare context for LLM
        context = f"""
You are a healthcare AI assistant helping to make a Prior Authorization decision.

**PA Request:**
- Member ID: {member_id}
- Provider ID: {provider_id}
- Procedure Code: {procedure_code}
- Clinical Notes: {clinical_notes}

**Member Information:**
{json.dumps(member_info, indent=2)}

**Provider Information:**
{json.dumps(provider_info, indent=2)}

**Clinical Guidelines:**
{json.dumps(guidelines, indent=2) if isinstance(guidelines, list) else guidelines}

**Historical Analytics:**
{analytics}

Based on all this information, should this PA be:
1. APPROVED
2. DENIED
3. PENDING (needs more information)

Provide your recommendation with clear reasoning.
"""
        
        # Call LLM
        response = self.llm_client.chat.completions.create(
            model=MCPConfig.AI_MODEL_NAME,
            messages=[
                {"role": "system", "content": "You are a healthcare PA decision support AI."},
                {"role": "user", "content": context}
            ],
            temperature=0.1,
            max_tokens=1000
        )
        
        decision = response.choices[0].message.content
        
        print("\n" + "="*80)
        print("🤖 AI DECISION")
        print("="*80)
        print(decision)
        print("="*80)
        
        return decision
    
    def batch_process(self, pa_requests: list):
        """Process multiple PA requests"""
        print(f"\n📦 Batch Processing {len(pa_requests)} PA Requests\n")
        
        results = []
        for i, request in enumerate(pa_requests, 1):
            print(f"\n{'='*80}")
            print(f"Processing PA Request {i}/{len(pa_requests)}")
            print(f"{'='*80}")
            
            try:
                decision = self.make_ai_decision(
                    member_id=request["member_id"],
                    provider_id=request["provider_id"],
                    procedure_code=request["procedure_code"],
                    clinical_notes=request["notes"]
                )
                
                results.append({
                    **request,
                    "decision": decision,
                    "status": "processed"
                })
            except Exception as e:
                results.append({
                    **request,
                    "decision": None,
                    "status": f"error: {str(e)}"
                })
        
        # Display summary
        print("\n" + "="*80)
        print("BATCH PROCESSING SUMMARY")
        print("="*80)
        for i, result in enumerate(results, 1):
            print(f"\n{i}. Member {result['member_id']} - Procedure {result['procedure_code']}")
            print(f"   Status: {result['status']}")
        
        return results

# ============================================================================
# SECTION 7: Convenience Functions
# ============================================================================

def quick_test_all():
    """Quick test of all MCP tools"""
    print("\n🧪 TESTING ALL MCP TOOLS\n")
    
    # Test Genie
    print("="*80)
    print("TESTING GENIE MCP")
    print("="*80)
    genie = GenieMCPClient()
    genie.test_queries()
    
    # Test Knowledge Assistant
    print("\n" + "="*80)
    print("TESTING KNOWLEDGE ASSISTANT")
    print("="*80)
    ka = KnowledgeAssistantClient()
    ka.test_queries()
    
    # Test UC Functions
    print("\n" + "="*80)
    print("TESTING UC FUNCTIONS")
    print("="*80)
    uc = UCFunctionsMCPClient()
    uc.test_lookups()
    
    print("\n✅ All tests complete!")

def process_single_pa():
    """Process a single PA request (example)"""
    processor = PAProcessor()
    
    result = processor.process_pa_request(
        member_id="1001",
        provider_id="PROV-123",
        procedure_code="73721",  # MRI Knee
        clinical_notes="Patient presents with chronic knee pain for 4 months. Failed conservative treatment including PT and NSAIDs."
    )
    
    return result

def get_ai_decision():
    """Get AI-powered decision for a PA request"""
    processor = PAProcessor()
    
    decision = processor.make_ai_decision(
        member_id="1001",
        provider_id="PROV-123",
        procedure_code="73721",
        clinical_notes="Patient has documented knee pain for 4+ months, failed conservative therapy including physical therapy and medication. Clinical exam shows limited range of motion."
    )
    
    return decision

def batch_process_pas():
    """Process multiple PA requests"""
    processor = PAProcessor()
    
    # Sample PA requests
    pa_requests = [
        {"member_id": "1001", "provider_id": "PROV-123", "procedure_code": "73721", "notes": "Knee pain, 4+ months"},
        {"member_id": "1002", "provider_id": "PROV-456", "procedure_code": "93458", "notes": "Cardiac symptoms"},
        {"member_id": "1003", "provider_id": "PROV-789", "procedure_code": "27447", "notes": "Severe knee arthritis"},
    ]
    
    results = processor.batch_process(pa_requests)
    return results

# ============================================================================
# SECTION 8: Main Entry Point
# ============================================================================

if __name__ == "__main__":
    """
    Usage examples:
    
    # In Databricks notebook:
    
    # 1. Quick test all tools
    quick_test_all()
    
    # 2. Process single PA
    result = process_single_pa()
    
    # 3. Get AI decision
    decision = get_ai_decision()
    
    # 4. Batch process
    results = batch_process_pas()
    
    # 5. Use individual clients
    genie = GenieMCPClient()
    genie.query("What's the PA approval rate?")
    
    ka = KnowledgeAssistantClient()
    ka.query("MRI knee guidelines?")
    
    uc = UCFunctionsMCPClient()
    uc.lookup_member("1001")
    """
    
    print("\n" + "="*80)
    print("MCP TOOLS DEMO - DATABRICKS NOTEBOOK")
    print("="*80)
    
    MCPConfig.print_config()
    
    print("\n💡 To use this in a Databricks notebook:")
    print("   1. Upload this file to your workspace")
    print("   2. Import: from mcp_tools_notebook_demo import *")
    print("   3. Run: quick_test_all()")
    print("\n" + "="*80 + "\n")

