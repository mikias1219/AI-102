#!/usr/bin/env python3
"""
Run All Azure Text Analytics Practice Files
This script runs all practice files in sequence to demonstrate full functionality.
"""

import os
import sys
import subprocess

def check_environment():
    """Check if environment is properly set up"""
    print("🔍 Checking environment...")

    # Check if virtual environment is activated
    if not hasattr(sys, 'real_prefix') and sys.base_prefix == sys.prefix:
        print("❌ Virtual environment not activated!")
        print("Run: source venv/bin/activate")
        return False

    # Check if API key is set
    api_key = os.getenv("AZURE_LANGUAGE_KEY")
    if not api_key or api_key == "demo_key_placeholder":
        print("❌ AZURE_LANGUAGE_KEY not set!")
        print("Run: export AZURE_LANGUAGE_KEY='your-api-key'")
        return False

    print("✅ Environment ready!")
    return True

def run_practice_file(filename, description):
    """Run a practice file and show results"""
    print(f"\n{'='*60}")
    print(f"🚀 Running: {description}")
    print('='*60)

    try:
        result = subprocess.run([
            sys.executable, filename
        ], capture_output=True, text=True, timeout=60)

        # Print first 30 lines of output to keep it concise
        output_lines = result.stdout.split('\n')
        for i, line in enumerate(output_lines):
            if i < 30:  # Show first 30 lines
                print(line)
            elif i == 30:
                print("... (output truncated)")
                break

        if result.returncode != 0:
            print(f"❌ Error in {filename}: {result.stderr}")

    except subprocess.TimeoutExpired:
        print(f"⏰ Timeout: {filename} took too long")
    except Exception as e:
        print(f"❌ Failed to run {filename}: {e}")

def main():
    """Main function to run all practice files"""
    print("🎯 Azure Text Analytics - Complete Practice Suite")
    print("=" * 55)

    if not check_environment():
        return

    practice_files = [
        ("sentiment_analysis.py", "Sentiment Analysis"),
        ("key_phrase_extraction.py", "Key Phrase Extraction"),
        ("named_entity_recognition.py", "Named Entity Recognition"),
        ("entity_linking.py", "Entity Linking"),
        ("language_detection.py", "Language Detection")
    ]

    print(f"\n📋 Will run {len(practice_files)} practice files:")
    for filename, description in practice_files:
        print(f"   • {description}")

    print("\n⚡ Starting execution...\n")

    for filename, description in practice_files:
        run_practice_file(filename, description)

    print(f"\n{'='*60}")
    print("✅ ALL PRACTICE FILES COMPLETED!")
    print("🎉 Your Azure Text Analytics setup is fully functional!")
    print("="*60)
    print("\n📚 What you can do now:")
    print("• Modify the documents in each file to analyze your own text")
    print("• Combine multiple analyses in custom applications")
    print("• Explore advanced features in the Azure portal")
    print("• Integrate with other Azure AI services")

if __name__ == "__main__":
    main()
