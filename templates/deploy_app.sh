#!/bin/bash

# Databricks App Deployment Script
# This script deploys your Streamlit app to Databricks Apps

set -e  # Exit on error

# Configuration
APP_NAME="your-app-name"
WORKSPACE_PATH="/Workspace/Users/your.email@company.com/${APP_NAME}"
SERVICE_PRINCIPAL_ID="your-service-principal-id"  # Get from: databricks apps list
MAS_ENDPOINT_ID="your-mas-endpoint-id"  # Get from Databricks UI
CATALOG_NAME="your_catalog"
SCHEMA_NAME="your_schema"

echo "🚀 Deploying ${APP_NAME} to Databricks Apps"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"

# Step 1: Upload files to workspace (as FILE type, not NOTEBOOK)
echo "📤 Step 1: Uploading files to workspace..."
databricks workspace import-dir . "${WORKSPACE_PATH}" \
  --exclude-pattern 'venv/*' \
  --exclude-pattern '.git/*' \
  --exclude-pattern '__pycache__/*' \
  --exclude-pattern '*.pyc' \
  --exclude-pattern '.DS_Store' \
  --overwrite

echo "✅ Files uploaded to ${WORKSPACE_PATH}"

# Step 2: Deploy or update app
echo "🔧 Step 2: Deploying app..."
if databricks apps list | grep -q "${APP_NAME}"; then
  echo "Updating existing app..."
  databricks apps update "${APP_NAME}" --source-code-path "${WORKSPACE_PATH}"
else
  echo "Creating new app..."
  databricks apps deploy "${APP_NAME}" --source-code-path "${WORKSPACE_PATH}"
fi

# Wait for deployment
echo "⏳ Waiting for app to start..."
sleep 10

# Step 3: Get service principal ID (if not provided)
if [ "${SERVICE_PRINCIPAL_ID}" == "your-service-principal-id" ]; then
  echo "🔍 Step 3: Getting service principal ID..."
  SERVICE_PRINCIPAL_ID=$(databricks apps list | grep "${APP_NAME}" | awk '{print $3}')
  echo "Service Principal ID: ${SERVICE_PRINCIPAL_ID}"
fi

# Step 4: Grant MAS endpoint permissions
echo "🔐 Step 4: Granting MAS endpoint permissions..."
databricks serving-endpoints update-permissions \
  --serving-endpoint-id "${MAS_ENDPOINT_ID}" \
  --principal-id "${SERVICE_PRINCIPAL_ID}" \
  --permission-level CAN_QUERY

echo "✅ Granted CAN_QUERY on MAS endpoint"

# Step 5: Grant catalog permissions
echo "🔐 Step 5: Granting catalog permissions..."
databricks grants update \
  --securable-type CATALOG \
  --full-name "${CATALOG_NAME}" \
  --principal "${SERVICE_PRINCIPAL_ID}" \
  --permission USE_CATALOG

databricks grants update \
  --securable-type SCHEMA \
  --full-name "${CATALOG_NAME}.${SCHEMA_NAME}" \
  --principal "${SERVICE_PRINCIPAL_ID}" \
  --permission USE_SCHEMA

echo "✅ Granted catalog and schema permissions"

# Step 6: Get app URL
echo "🌐 Step 6: Getting app URL..."
APP_URL=$(databricks apps list | grep "${APP_NAME}" | awk '{print $4}')

echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "✅ Deployment complete!"
echo "🌐 App URL: ${APP_URL}"
echo "📋 App Name: ${APP_NAME}"
echo "🔑 Service Principal: ${SERVICE_PRINCIPAL_ID}"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "🧪 Test your app:"
echo "   curl ${APP_URL}"
echo ""
echo "📊 View logs:"
echo "   databricks apps logs ${APP_NAME}"

