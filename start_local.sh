#!/bin/bash

# Healthcare Payor AI - Local App Startup Script

set -e  # Exit on error

APP_FILE="enhanced_healthcare_payor_app_mcp.py"
PORT=8501

echo "╔══════════════════════════════════════════════════════════════════════╗"
echo "║  🚀 Starting Healthcare Payor AI App (Local)                         ║"
echo "╚══════════════════════════════════════════════════════════════════════╝"
echo ""

# Check if config.py exists
if [ ! -f "config.py" ]; then
    echo "❌ Error: config.py not found!"
    echo "   Please make sure you're in the project directory."
    exit 1
fi

# Check if app file exists
if [ ! -f "$APP_FILE" ]; then
    echo "❌ Error: $APP_FILE not found!"
    exit 1
fi

# Check if streamlit is installed
if ! command -v streamlit &> /dev/null; then
    echo "❌ Error: streamlit not installed!"
    echo ""
    echo "Install with:"
    echo "  pip install -r requirements.txt"
    exit 1
fi

echo "✅ Configuration found"
echo "✅ Streamlit installed"
echo ""
echo "📋 Starting app..."
echo "   File: $APP_FILE"
echo "   Port: $PORT"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "🌐 App will be available at: http://localhost:$PORT"
echo ""
echo "Press Ctrl+C to stop the app"
echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""

# Start streamlit
python -m streamlit run "$APP_FILE" --server.port $PORT

