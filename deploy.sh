#!/bin/bash

# Healthcare Payor AI - Databricks App Deployment Script
# Run this after updating config.py or any code changes

set -e  # Exit on error

APP_NAME="healthcare-payor-ai-pa"
WORKSPACE_PATH="/Workspace/Users/vik.malhotra@databricks.com/${APP_NAME}"

echo "╔══════════════════════════════════════════════════════════════════════╗"
echo "║  🚀 Deploying ${APP_NAME} to Databricks Apps                        ║"
echo "╚══════════════════════════════════════════════════════════════════════╝"
echo ""

# Step 1: Upload files
echo "📤 Step 1/3: Uploading files to workspace..."
databricks workspace import-dir . "${WORKSPACE_PATH}" \
  --exclude-pattern 'venv/*' \
  --exclude-pattern '.git/*' \
  --exclude-pattern '__pycache__/*' \
  --exclude-pattern '*.pyc' \
  --exclude-pattern '.DS_Store' \
  --exclude-pattern 'streamlit.log' \
  --overwrite

if [ $? -eq 0 ]; then
  echo "✅ Files uploaded successfully!"
else
  echo "❌ Failed to upload files"
  exit 1
fi

echo ""

# Step 2: Update app
echo "🔧 Step 2/3: Updating Databricks App..."
databricks apps update "${APP_NAME}" --source-code-path "${WORKSPACE_PATH}"

if [ $? -eq 0 ]; then
  echo "✅ App updated successfully!"
else
  echo "❌ Failed to update app"
  exit 1
fi

echo ""

# Wait for app to restart
echo "⏳ Waiting for app to restart (30 seconds)..."
sleep 30

echo ""

# Step 3: Get app info
echo "🌐 Step 3/3: Getting app information..."
APP_INFO=$(databricks apps list | grep "${APP_NAME}")

if [ -n "$APP_INFO" ]; then
  echo "$APP_INFO"
  
  # Extract URL (4th column)
  APP_URL=$(echo "$APP_INFO" | awk '{print $4}')
  
  echo ""
  echo "╔══════════════════════════════════════════════════════════════════════╗"
  echo "║  ✅ DEPLOYMENT COMPLETE!                                             ║"
  echo "╚══════════════════════════════════════════════════════════════════════╝"
  echo ""
  echo "🌐 App URL: ${APP_URL}"
  echo ""
  echo "📋 Next Steps:"
  echo "   1. Open: ${APP_URL}"
  echo "   2. Test the app with your updated config"
  echo "   3. View logs: databricks apps logs ${APP_NAME}"
  echo ""
  echo "🔍 Check logs for any issues:"
  echo "   databricks apps logs ${APP_NAME} --tail 50"
  echo ""
else
  echo "⚠️  App deployed but couldn't retrieve info"
  echo "   Check manually: databricks apps list"
fi

echo "🎉 Done!"

