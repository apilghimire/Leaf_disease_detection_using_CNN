#!/bin/bash

# Rice Leaf Disease Detection - Quick Launch Script
# This script activates the environment and launches the Streamlit app

set -e  # Exit on any error

echo ""
echo "╔════════════════════════════════════════════════════════════╗"
echo "║                                                            ║"
echo "║     🌾 RICE LEAF DISEASE DETECTION - LAUNCHER 🌾          ║"
echo "║                                                            ║"
echo "╚════════════════════════════════════════════════════════════╝"
echo ""

# Check if .venv exists
if [ ! -d ".venv" ]; then
    echo "❌ ERROR: Virtual environment not found!"
    echo "   Expected: .venv directory"
    echo ""
    echo "📋 Create it with:"
    echo "   python3 -m venv .venv"
    exit 1
fi

# Activate virtual environment
echo "📦 Activating virtual environment..."
source .venv/bin/activate

# Check if streamlit is installed
if ! command -v streamlit &> /dev/null; then
    echo "⚠️  Streamlit not found. Installing..."
    pip install -q streamlit
fi

echo "✅ Environment ready!"
echo ""

# Run verification
echo "🔍 Running setup verification..."
python3 verify_setup.py

# Check if verification passed
if [ $? -ne 0 ]; then
    echo ""
    echo "⚠️  Setup verification failed!"
    echo "   Please fix the issues above and try again"
    exit 1
fi

echo ""
echo "🚀 Launching Streamlit application..."
echo "   Local URL: http://localhost:8501"
echo ""
echo "💡 Press Ctrl+C to stop the application"
echo ""

# Launch Streamlit
streamlit run app.py
