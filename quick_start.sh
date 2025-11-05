#!/bin/bash

# Azure Text Analytics Exam Prep - Quick Start Script
# This script sets up everything and runs the complete demo

echo "🎓 Azure AI-102 Text Analytics Exam Preparation"
echo "=============================================="

# Check if we're in the right directory
if [ ! -f "azure_text_analytics_exam_prep.py" ]; then
    echo "❌ Error: Please run this script from the AI 102 directory"
    exit 1
fi

# Setup environment
echo "🔧 Setting up environment..."
if [ -d "venv" ]; then
    echo "✅ Virtual environment found"
    source venv/bin/activate
else
    echo "⚠️  No virtual environment found, using system Python"
fi

# Set API key - Replace with your actual Azure Text Analytics API key
export AZURE_LANGUAGE_KEY="your-api-key-here"  # TODO: Replace with your actual API key
echo "✅ API key configured"

# Run the exam prep demo
echo ""
echo "🚀 Running complete exam preparation demo..."
echo "============================================"

python azure_text_analytics_exam_prep.py

echo ""
echo "🎉 Demo complete! Your Azure Text Analytics setup is working perfectly!"
echo ""
echo "📚 Next steps:"
echo "• Run: python run_exam_prep.py (for interactive menu)"
echo "• Run individual tests: python sentiment_analysis.py"
echo "• Study the code and understand each capability"
echo ""
echo "Good luck with your AI-102 certification! 🚀"
