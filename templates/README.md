# MAS Integration Templates

This directory contains production-ready templates for integrating with Databricks Multi-Agent Supervisor (MAS) endpoints.

## Templates Available

### 1. `mas_client_template.py`
Complete MAS client implementation using best practices.

**Features:**
- ✅ Uses `workspace_client.api_client.do()` for reliability
- ✅ Auto-authentication for local and cloud environments
- ✅ No proxy issues
- ✅ Full response content (not just metadata)
- ✅ Health check functionality
- ✅ Error handling

**Usage:**
```python
from mas_client_template import get_mas_client

# Initialize client
client = get_mas_client(
    workspace_hostname="",  # Empty for auto-detect
    mas_endpoint_name="your-mas-endpoint",
    mas_model_name="your-mas-endpoint",
    profile=""  # Empty for cloud, or "DEFAULT_azure" for local
)

# Query MAS
result = client.query_mas("What is member 1001's eligibility?")
print(result["result"])
```

### 2. `app.yaml.template`
Configuration for Databricks Apps deployment.

**Key Points:**
- ✅ Empty `DATABRICKS_PROFILE` and `WORKSPACE_HOSTNAME` for auto-detection
- ✅ No `--server.port` or `--server.address` (Databricks Apps handles this)
- ✅ Environment variables for catalog and MAS endpoint

**Usage:**
1. Copy to your project root as `app.yaml`
2. Update values: `CATALOG_NAME`, `SCHEMA_NAME`, `MAS_ENDPOINT_NAME`
3. Keep `DATABRICKS_PROFILE` and `WORKSPACE_HOSTNAME` empty for cloud

### 3. `deploy_app.sh`
Bash script for deploying to Databricks Apps.

**Features:**
- ✅ Uploads files to workspace (as FILE type)
- ✅ Deploys or updates app
- ✅ Grants MAS endpoint permissions
- ✅ Grants catalog/schema permissions
- ✅ Returns app URL

**Usage:**
```bash
# 1. Update configuration in script
APP_NAME="your-app-name"
SERVICE_PRINCIPAL_ID="get-from-databricks-apps-list"
MAS_ENDPOINT_ID="get-from-databricks-ui"
CATALOG_NAME="your_catalog"

# 2. Make executable
chmod +x deploy_app.sh

# 3. Run
./deploy_app.sh
```

## Quick Start

1. **Copy MAS client template:**
   ```bash
   cp templates/mas_client_template.py mcp_mas_client.py
   ```

2. **Copy app.yaml template:**
   ```bash
   cp templates/app.yaml.template app.yaml
   # Edit app.yaml with your values
   ```

3. **Copy deployment script:**
   ```bash
   cp templates/deploy_app.sh deploy.sh
   chmod +x deploy.sh
   # Edit deploy.sh with your values
   ```

4. **Update your config.py:**
   ```python
   CATALOG_NAME = "your_catalog"
   SCHEMA_NAME = "your_schema"
   MAS_ENDPOINT_NAME = "your-mas-endpoint"
   DATABRICKS_PROFILE = "DEFAULT_azure"  # For local
   WORKSPACE_HOSTNAME = ""  # For auto-detect
   ```

5. **Test locally:**
   ```bash
   python mcp_mas_client.py
   ```

6. **Deploy to cloud:**
   ```bash
   ./deploy.sh
   ```

## Best Practices

See `docs/MAS_INTEGRATION_BEST_PRACTICES.md` for detailed documentation on:
- ✅ Authentication patterns
- ✅ REST API vs SDK decision guide
- ✅ Common pitfalls and solutions
- ✅ Testing checklist
- ✅ The Golden Rules

## Support

If you encounter issues:
1. Check `docs/MAS_INTEGRATION_BEST_PRACTICES.md`
2. Review app logs: `databricks apps logs your-app-name`
3. Verify permissions on MAS endpoint and Unity Catalog
4. Test MAS endpoint directly with curl

## Version History

- **v1.0** (Nov 2025): Initial templates based on Healthcare Payor AI project
  - Tested in production
  - Handles all common pitfalls
  - Works in both local and cloud environments

