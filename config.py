"""
Configuration file for Healthcare Payor AI System
Update these values for your deployment environment
"""

# =============================================================================
# UNITY CATALOG CONFIGURATION
# =============================================================================

# Unity Catalog Configuration
CATALOG_NAME = "rtpa_catalog_poc_vik"  # Update this for your catalog
SCHEMA_NAME = "payor_pa"  # Update this for your schema

# =============================================================================
# DATABRICKS CONFIGURATION
# =============================================================================

# Databricks Profile (for local development)
DATABRICKS_PROFILE = "DEFAULT_azure"  # Update this for your profile

# Workspace Configuration
# Note: In cloud deployment, this is automatically detected by Databricks SDK
WORKSPACE_HOSTNAME = "adb-984752964297111.11.azuredatabricks.net"  # Update this for your workspace

# =============================================================================
# MULTIAGENT ORCHESTRATOR (MAS) CONFIGURATION
# =============================================================================

# Multiagent Orchestrator Endpoint Configuration
# The MAS endpoint coordinates Genie, UC Functions, and Knowledge Assistant
MAS_ENDPOINT_NAME = "mas-66843bf8-endpoint"  # Update this for your MAS endpoint
MAS_MODEL_NAME = "mas-66843bf8-endpoint"  # Model identifier for MAS endpoint

# =============================================================================
# CLOUD DEPLOYMENT CONFIGURATION
# =============================================================================

# For cloud deployment, these can be overridden by environment variables
import os

# Override with environment variables if they exist (for cloud deployment)
CATALOG_NAME = os.getenv("CATALOG_NAME", CATALOG_NAME)
SCHEMA_NAME = os.getenv("SCHEMA_NAME", SCHEMA_NAME)
DATABRICKS_PROFILE = os.getenv("DATABRICKS_PROFILE", DATABRICKS_PROFILE)
WORKSPACE_HOSTNAME = os.getenv("WORKSPACE_HOSTNAME", WORKSPACE_HOSTNAME)
MAS_ENDPOINT_NAME = os.getenv("MAS_ENDPOINT_NAME", MAS_ENDPOINT_NAME)
MAS_MODEL_NAME = os.getenv("MAS_MODEL_NAME", MAS_MODEL_NAME)

# In cloud environments, set WORKSPACE_HOSTNAME to auto-detect if not provided
if not WORKSPACE_HOSTNAME or WORKSPACE_HOSTNAME == "":
    WORKSPACE_HOSTNAME = "auto-detect"

# In cloud environments, set DATABRICKS_PROFILE to auto-detect if not provided
if not DATABRICKS_PROFILE or DATABRICKS_PROFILE == "":
    DATABRICKS_PROFILE = "auto-detect"

# =============================================================================
# CONFIGURATION VALIDATION
# =============================================================================

def validate_config():
    """Validate that all required configuration is set"""
    required_configs = {
        "CATALOG_NAME": CATALOG_NAME,
        "SCHEMA_NAME": SCHEMA_NAME,
        "MAS_ENDPOINT_NAME": MAS_ENDPOINT_NAME,
        "MAS_MODEL_NAME": MAS_MODEL_NAME
    }
    
    # WORKSPACE_HOSTNAME and DATABRICKS_PROFILE are optional - can be auto-detected in cloud environments
    if WORKSPACE_HOSTNAME and WORKSPACE_HOSTNAME != "auto-detect":
        required_configs["WORKSPACE_HOSTNAME"] = WORKSPACE_HOSTNAME
    if DATABRICKS_PROFILE and DATABRICKS_PROFILE != "auto-detect":
        required_configs["DATABRICKS_PROFILE"] = DATABRICKS_PROFILE
    
    missing_configs = [key for key, value in required_configs.items() if not value]
    
    if missing_configs:
        raise ValueError(f"Missing required configuration: {', '.join(missing_configs)}")
    
    return True

if __name__ == "__main__":
    validate_config()
    print("✅ Configuration is valid!")
    print(f"\n📊 Unity Catalog:")
    print(f"  Catalog: {CATALOG_NAME}")
    print(f"  Schema: {SCHEMA_NAME}")
    print(f"\n🔧 Databricks:")
    print(f"  Profile: {DATABRICKS_PROFILE}")
    print(f"  Workspace: {WORKSPACE_HOSTNAME}")
    print(f"\n🤖 Multiagent Orchestrator (MAS):")
    print(f"  Endpoint: {MAS_ENDPOINT_NAME}")
    print(f"  Model: {MAS_MODEL_NAME}")
    print(f"  Tools: Genie, UC Functions, Knowledge Assistant (coordinated by MAS)")
