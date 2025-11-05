#!/usr/bin/env python3
"""
Quick Start Script for Azure Text Analytics Practice
This script helps you test your Azure Text Analytics setup with a simple example.
"""

import os
import sys

def check_setup():
    """Check if the environment is properly set up"""
    print("🔍 Checking your setup...")

    # Check if virtual environment is activated
    if not hasattr(sys, 'real_prefix') and sys.base_prefix == sys.prefix:
        print("⚠️  Warning: Virtual environment not activated")
        print("   Run: source venv/bin/activate")
    else:
        print("✅ Virtual environment is active")

    # Check if API key is set
    api_key = os.getenv("AZURE_LANGUAGE_KEY")
    if api_key and api_key != "demo_key_placeholder":
        print("✅ AZURE_LANGUAGE_KEY environment variable is set")
        return True
    else:
        print("❌ AZURE_LANGUAGE_KEY environment variable not set or is placeholder")
        print("\n📋 To set your API key:")
        print("   1. Go to Azure Portal: https://portal.azure.com")
        print("   2. Navigate to: jobmatchlanguageservice -> Keys and Endpoint")
        print("   3. Copy Key 1 or Key 2")
        print("   4. Run: export AZURE_LANGUAGE_KEY='your-actual-key-here'")
        return False

def test_connection():
    """Test connection to Azure Text Analytics"""
    try:
        from azure.ai.textanalytics import TextAnalyticsClient
        from azure.core.credentials import AzureKeyCredential

        endpoint = "https://jobmatchlanguageservice.cognitiveservices.azure.com/"
        key = os.getenv("AZURE_LANGUAGE_KEY")

        print("\n🔗 Testing connection to Azure Text Analytics...")
        client = TextAnalyticsClient(endpoint=endpoint, credential=AzureKeyCredential(key))

        # Simple language detection test
        test_docs = ["Hello world"]
        response = client.detect_language(test_docs)

        if not response[0].is_error:
            detected_lang = response[0].primary_language.name
            confidence = response[0].primary_language.confidence_score
            print(f"✅ Connection successful!")
            print(f"   Test result: '{test_docs[0]}' -> {detected_lang} ({confidence:.2f})")
            return True
        else:
            print(f"❌ API Error: {response[0].error}")
            return False

    except Exception as e:
        print(f"❌ Connection failed: {e}")
        return False

def run_examples():
    """Run a quick example from each practice file"""
    print("\n🚀 Running quick examples from each practice file...")

    try:
        from azure.ai.textanalytics import TextAnalyticsClient
        from azure.core.credentials import AzureKeyCredential

        endpoint = "https://jobmatchlanguageservice.cognitiveservices.azure.com/"
        key = os.getenv("AZURE_LANGUAGE_KEY")
        client = TextAnalyticsClient(endpoint=endpoint, credential=AzureKeyCredential(key))

        # Language Detection
        print("\n1. 🌍 Language Detection:")
        docs = ["Hello, how are you?", "Bonjour, comment allez-vous?"]
        response = client.detect_language(docs)
        for i, doc in enumerate(response):
            if not doc.is_error:
                print(f"   '{docs[i]}' -> {doc.primary_language.name} ({doc.primary_language.iso6391_name})")

        # Sentiment Analysis
        print("\n2. 😊 Sentiment Analysis:")
        docs = ["I love this product!", "This is terrible."]
        response = client.analyze_sentiment(docs)
        for i, doc in enumerate(response):
            if not doc.is_error:
                print(f"   '{docs[i]}' -> {doc.sentiment} ({doc.confidence_scores.positive:.2f})")

        # Key Phrase Extraction
        print("\n3. 🔑 Key Phrase Extraction:")
        docs = ["Azure Text Analytics provides powerful language processing capabilities."]
        response = client.extract_key_phrases(docs)
        for i, doc in enumerate(response):
            if not doc.is_error:
                print(f"   '{docs[i]}' -> {', '.join(doc.key_phrases)}")

        print("\n✅ All examples completed successfully!")
        print("\n📁 You can now run the full practice files:")
        print("   python sentiment_analysis.py")
        print("   python key_phrase_extraction.py")
        print("   python named_entity_recognition.py")
        print("   python entity_linking.py")
        print("   python language_detection.py")

    except Exception as e:
        print(f"❌ Error running examples: {e}")

def main():
    """Main function"""
    print("🎯 Azure Text Analytics Quick Start")
    print("=" * 40)

    if check_setup():
        if test_connection():
            run_examples()
        else:
            print("\n❌ Cannot proceed without successful connection.")
    else:
        print("\n💡 Tip: Run this script again after setting your API key!")

if __name__ == "__main__":
    main()
