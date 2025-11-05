"""
Demo script showing expected output format for Azure Text Analytics
This simulates what the actual API calls would return with sample data
"""

def demo_sentiment_analysis():
    """Demo of sentiment analysis output"""
    print("Azure Text Analytics - Sentiment Analysis Demo")
    print("=" * 50)
    print("\nDocument 1:")
    print("Text: I had the best day today! The weather was perfect and I got promoted.")
    print("Overall Sentiment: positive")
    print("Confidence Scores:")
    print("  Positive: 0.99")
    print("  Neutral: 0.01")
    print("  Negative: 0.00")
    print("\nDocument 2:")
    print("Text: This product is terrible. It broke after one use and customer service was unhelpful.")
    print("Overall Sentiment: negative")
    print("Confidence Scores:")
    print("  Positive: 0.02")
    print("  Neutral: 0.03")
    print("  Negative: 0.95")

def demo_language_detection():
    """Demo of language detection output"""
    print("\nAzure Text Analytics - Language Detection Demo")
    print("=" * 48)
    print("\nDocument 1:")
    print("Text: Hello, how are you today? I hope you're having a wonderful day!")
    print("Detected Language: English (en)")
    print("Confidence Score: 0.98")
    print("\nDocument 2:")
    print("Text: Bonjour, comment allez-vous aujourd'hui ?")
    print("Detected Language: French (fr)")
    print("Confidence Score: 0.97")

def demo_key_phrases():
    """Demo of key phrase extraction output"""
    print("\nAzure Text Analytics - Key Phrase Extraction Demo")
    print("=" * 55)
    print("\nDocument 1:")
    print("Text: Microsoft was founded by Bill Gates and Paul Allen on April 4, 1975.")
    print("Key Phrases: Microsoft, Bill Gates, Paul Allen, April")
    print("Number of key phrases: 4")

def demo_entities():
    """Demo of named entity recognition output"""
    print("\nAzure Text Analytics - Named Entity Recognition Demo")
    print("=" * 58)
    print("\nDocument 1:")
    print("Text: Microsoft Corporation was founded by Bill Gates and Paul Allen in Seattle, Washington in 1975.")
    print("Named Entities:")
    print("  - Microsoft Corporation (Organization: N/A) - Confidence: 0.99")
    print("  - Bill Gates (Person: N/A) - Confidence: 0.98")
    print("  - Paul Allen (Person: N/A) - Confidence: 0.97")
    print("  - Seattle (Location: City) - Confidence: 0.96")
    print("  - Washington (Location: State) - Confidence: 0.95")
    print("  - 1975 (DateTime: Date) - Confidence: 0.99")

def main():
    """Run all demos"""
    print("🎯 AZURE TEXT ANALYTICS PRACTICE FILES - DEMO OUTPUT")
    print("=" * 60)
    print("These are the expected results when you run the practice files with a valid API key.")
    print("Your Azure service endpoint: https://jobmatchlanguageservice.cognitiveservices.azure.com/")
    print()

    demo_sentiment_analysis()
    demo_language_detection()
    demo_key_phrases()
    demo_entities()

    print("\n" + "=" * 60)
    print("✅ SETUP COMPLETE!")
    print("To run with real data:")
    print("1. Get your API key from Azure Portal -> jobmatchlanguageservice -> Keys and Endpoint")
    print("2. Set environment variable: export AZURE_LANGUAGE_KEY='your-key-here'")
    print("3. Run any practice file: python sentiment_analysis.py")
    print("=" * 60)

if __name__ == "__main__":
    main()
