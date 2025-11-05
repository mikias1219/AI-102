#!/usr/bin/env python3
"""
Azure Text Analytics Exam Preparation Script
Complete demonstration of all 5 language service capabilities for AI-102 certification
"""

import os
from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential

# ========== CONFIGURATION ==========
ENDPOINT = "https://jobmatchlanguageservice.cognitiveservices.azure.com/"
API_KEY = os.getenv("AZURE_LANGUAGE_KEY", "your-api-key-here")  # Replace with your actual API key

def create_client():
    """Create authenticated Text Analytics client"""
    try:
        credential = AzureKeyCredential(API_KEY)
        client = TextAnalyticsClient(endpoint=ENDPOINT, credential=credential)
        print("✅ Successfully connected to Azure Text Analytics")
        return client
    except Exception as e:
        print(f"❌ Connection failed: {e}")
        return None

def demo_sentiment_analysis(client):
    """AI-102: Sentiment Analysis - Analyze positive/negative/neutral sentiment"""
    print("\n" + "="*70)
    print("🎭 SENTIMENT ANALYSIS")
    print("Analyzes text to determine positive, negative, or neutral sentiment")
    print("="*70)

    documents = [
        "I love this new AI course! The content is excellent and very helpful.",
        "This tutorial is confusing and poorly explained.",
        "The exam preparation materials are adequate for basic understanding."
    ]

    try:
        response = client.analyze_sentiment(documents=documents)
        for i, doc in enumerate(response):
            if not doc.is_error:
                print(f"\n📄 Document {i+1}:")
                print(f"   Text: {documents[i][:60]}...")
                print(f"   Overall Sentiment: {doc.sentiment.upper()}")
                print(f"   Confidence Scores:")
                print(f"     Positive: {doc.confidence_scores.positive:.3f}")
                print(f"     Neutral: {doc.confidence_scores.neutral:.3f}")
                print(f"     Negative: {doc.confidence_scores.negative:.3f}")

                # Show sentence-level analysis
                if doc.sentences and len(doc.sentences) > 1:
                    print("   Sentence Analysis:")
                    for j, sentence in enumerate(doc.sentences):
                        print(f"     Sentence {j+1}: {sentence.sentiment} ({sentence.confidence_scores.positive:.2f})")

    except Exception as e:
        print(f"❌ Sentiment analysis error: {e}")

def demo_key_phrase_extraction(client):
    """AI-102: Key Phrase Extraction - Extract important phrases"""
    print("\n" + "="*70)
    print("🔑 KEY PHRASE EXTRACTION")
    print("Identifies the most important phrases in text documents")
    print("="*70)

    documents = [
        "Machine learning algorithms process large datasets to find patterns and make predictions.",
        "Natural language processing combines linguistics and artificial intelligence to understand human text.",
        "Cloud computing provides scalable resources over the internet for modern applications."
    ]

    try:
        response = client.extract_key_phrases(documents=documents)
        for i, doc in enumerate(response):
            if not doc.is_error:
                print(f"\n📄 Document {i+1}:")
                print(f"   Text: {documents[i][:60]}...")
                print(f"   Key Phrases ({len(doc.key_phrases)}):")
                for phrase in doc.key_phrases:
                    print(f"     • {phrase}")

    except Exception as e:
        print(f"❌ Key phrase extraction error: {e}")

def demo_named_entity_recognition(client):
    """AI-102: Named Entity Recognition - Identify entities like persons, organizations, locations"""
    print("\n" + "="*70)
    print("👥 NAMED ENTITY RECOGNITION (NER)")
    print("Identifies persons, organizations, locations, dates, and other entities")
    print("="*70)

    documents = [
        "Bill Gates founded Microsoft Corporation in Seattle, Washington in 1975.",
        "The Nobel Prize in Physics was awarded to Marie Curie in 1903.",
        "Google LLC is headquartered in Mountain View, California."
    ]

    try:
        response = client.recognize_entities(documents=documents)
        for i, doc in enumerate(response):
            if not doc.is_error:
                print(f"\n📄 Document {i+1}:")
                print(f"   Text: {documents[i][:60]}...")
                print(f"   Entities Found ({len(doc.entities)}):")
                for entity in doc.entities:
                    print(f"     • {entity.text} → {entity.category} ({entity.confidence_score:.2f})")

    except Exception as e:
        print(f"❌ Named entity recognition error: {e}")

def demo_entity_linking(client):
    """AI-102: Entity Linking - Link entities to knowledge bases like Wikipedia"""
    print("\n" + "="*70)
    print("🔗 ENTITY LINKING")
    print("Links recognized entities to external knowledge bases (Wikipedia, etc.)")
    print("="*70)

    documents = [
        "Albert Einstein developed the theory of relativity.",
        "Paris is the capital of France.",
        "Shakespeare wrote Romeo and Juliet."
    ]

    try:
        response = client.recognize_linked_entities(documents=documents)
        for i, doc in enumerate(response):
            if not doc.is_error:
                print(f"\n📄 Document {i+1}:")
                print(f"   Text: {documents[i][:60]}...")
                if doc.entities:
                    for entity in doc.entities:
                        print(f"     • {entity.name} → {entity.url}")
                        print(f"       Data Source: {entity.data_source}")
                else:
                    print("     No linked entities found")

    except Exception as e:
        print(f"❌ Entity linking error: {e}")

def demo_language_detection(client):
    """AI-102: Language Detection - Automatically detect language"""
    print("\n" + "="*70)
    print("🌍 LANGUAGE DETECTION")
    print("Automatically identifies the language of text documents")
    print("="*70)

    documents = [
        "Hello, how are you today?",
        "Bonjour, comment allez-vous?",
        "Hola, ¿cómo estás?",
        "Guten Tag, wie geht es Ihnen?",
        "こんにちは、今日はお元気ですか？"
    ]

    try:
        response = client.detect_language(documents=documents)
        for i, doc in enumerate(response):
            if not doc.is_error:
                print(f"\n📄 Document {i+1}:")
                print(f"   Text: {documents[i]}")
                print(f"   Detected: {doc.primary_language.name} ({doc.primary_language.iso6391_name})")
                print(f"   Confidence: {doc.primary_language.confidence_score:.3f}")

    except Exception as e:
        print(f"❌ Language detection error: {e}")

def show_exam_topics():
    """Show AI-102 exam topics covered by this demo"""
    print("\n" + "="*100)
    print("📚 AZURE AI-102 EXAM TOPICS COVERED")
    print("="*100)
    print("""
🎯 LANGUAGE SERVICE CAPABILITIES:

1. SENTIMENT ANALYSIS
   • Analyze positive/negative/neutral sentiment
   • Confidence scores for each sentiment type
   • Sentence-level sentiment analysis

2. KEY PHRASE EXTRACTION
   • Extract important phrases from text
   • Identify main topics and concepts

3. NAMED ENTITY RECOGNITION (NER)
   • Person names, organizations, locations
   • Date/time entities, quantities, etc.
   • Entity categorization and confidence scores

4. ENTITY LINKING
   • Link entities to knowledge bases
   • Wikipedia integration
   • External data source connections

5. LANGUAGE DETECTION
   • Automatic language identification
   • ISO language codes
   • Multi-language confidence scoring

🔧 TECHNICAL CONCEPTS:
• REST API integration
• Authentication with API keys
• Error handling and batch processing
• Response parsing and data extraction
• Azure Cognitive Services architecture
    """)
    print("="*100)

def main():
    """Main exam preparation demo"""
    print("🎓 AZURE AI-102 TEXT ANALYTICS EXAM PREPARATION")
    print("Complete demonstration of all 5 language service capabilities")
    print("="*70)

    # Create client
    client = create_client()
    if not client:
        print("❌ Cannot proceed without Azure connection")
        return

    # Run all demos
    demo_sentiment_analysis(client)
    demo_key_phrase_extraction(client)
    demo_named_entity_recognition(client)
    demo_entity_linking(client)
    demo_language_detection(client)

    # Show exam topics
    show_exam_topics()

    print("\n🎉 EXAM PREPARATION COMPLETE!")
    print("You now understand all Azure Text Analytics capabilities for AI-102 certification!")

if __name__ == "__main__":
    main()
