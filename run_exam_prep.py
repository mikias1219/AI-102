#!/usr/bin/env python3
"""
Quick Run Script for Azure Text Analytics Exam Preparation
"""

import subprocess
import sys
import os

def setup_environment():
    """Setup the Python environment"""
    print("🔧 Setting up environment...")

    # Check if we're in the right directory
    if not os.path.exists("azure_text_analytics_exam_prep.py"):
        print("❌ Please run this script from the AI 102 directory")
        return False

    # Activate virtual environment if it exists
    if os.path.exists("venv/bin/activate"):
        print("✅ Virtual environment found")
        return True
    else:
        print("⚠️  No virtual environment found, using system Python")
        return True

def run_demo():
    """Run the main exam preparation demo"""
    print("\n🚀 Running Azure Text Analytics Exam Preparation Demo...")
    print("=" * 60)

    try:
        # Run the main demo script
        result = subprocess.run([sys.executable, "azure_text_analytics_exam_prep.py"],
                              capture_output=True, text=True, timeout=120)

        print(result.stdout)

        if result.returncode != 0:
            print(f"❌ Error: {result.stderr}")

    except subprocess.TimeoutExpired:
        print("⏰ Demo timed out (this can happen with entity linking)")
    except Exception as e:
        print(f"❌ Failed to run demo: {e}")

def show_menu():
    """Show available options"""
    print("\n" + "="*50)
    print("🎯 AZURE TEXT ANALYTICS EXAM PREP MENU")
    print("="*50)
    print("Choose what to run:")
    print("1. Complete Exam Demo (all 5 capabilities)")
    print("2. Individual Capability Tests")
    print("3. Study Guide")
    print("4. Exit")
    print("="*50)

    while True:
        choice = input("Enter your choice (1-4): ").strip()

        if choice == "1":
            run_demo()
            break
        elif choice == "2":
            show_individual_tests()
            break
        elif choice == "3":
            show_study_guide()
            break
        elif choice == "4":
            print("👋 Goodbye!")
            return
        else:
            print("❌ Invalid choice. Please enter 1-4.")

def show_individual_tests():
    """Show menu for individual capability tests"""
    print("\n" + "="*50)
    print("🧪 INDIVIDUAL CAPABILITY TESTS")
    print("="*50)
    print("Available tests:")
    print("1. Sentiment Analysis")
    print("2. Key Phrase Extraction")
    print("3. Named Entity Recognition")
    print("4. Entity Linking")
    print("5. Language Detection")
    print("6. Back to main menu")
    print("="*50)

    while True:
        choice = input("Enter your choice (1-6): ").strip()

        test_files = {
            "1": "sentiment_analysis.py",
            "2": "key_phrase_extraction.py",
            "3": "named_entity_recognition.py",
            "4": "entity_linking.py",
            "5": "language_detection.py"
        }

        if choice in test_files:
            run_individual_test(test_files[choice])
            break
        elif choice == "6":
            show_menu()
            return
        else:
            print("❌ Invalid choice. Please enter 1-6.")

def run_individual_test(filename):
    """Run an individual test file"""
    print(f"\n🚀 Running {filename}...")
    try:
        result = subprocess.run([sys.executable, filename],
                              capture_output=True, text=True, timeout=60)

        print(result.stdout)

        if result.returncode != 0:
            print(f"❌ Error: {result.stderr}")

    except subprocess.TimeoutExpired:
        print("⏰ Test timed out")
    except Exception as e:
        print(f"❌ Failed to run test: {e}")

def show_study_guide():
    """Show study guide"""
    print("\n" + "="*50)
    print("📚 AZURE TEXT ANALYTICS STUDY GUIDE")
    print("="*50)
    print("""
🎯 KEY EXAM CONCEPTS:

1. SENTIMENT ANALYSIS:
   • Input: Text documents
   • Output: positive/negative/neutral + confidence scores
   • Use case: Customer feedback analysis

2. KEY PHRASE EXTRACTION:
   • Input: Text documents
   • Output: List of important phrases
   • Use case: Content summarization, topic identification

3. NAMED ENTITY RECOGNITION:
   • Input: Text documents
   • Output: Entities with categories (Person, Organization, Location, etc.)
   • Use case: Information extraction, data structuring

4. ENTITY LINKING:
   • Input: Text with entities
   • Output: Links to knowledge bases (Wikipedia, etc.)
   • Use case: Entity disambiguation, enriched data

5. LANGUAGE DETECTION:
   • Input: Text documents
   • Output: Language code + confidence
   • Use case: Multilingual content routing

🔧 TECHNICAL REQUIREMENTS:
• Azure subscription with Text Analytics resource
• API key authentication
• HTTPS endpoint
• JSON request/response format
• Rate limits: 1000 calls/minute
    """)
    print("="*50)

def main():
    """Main function"""
    if not setup_environment():
        return

    show_menu()

if __name__ == "__main__":
    main()
