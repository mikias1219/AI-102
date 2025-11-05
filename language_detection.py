"""
Azure Text Analytics - Language Detection Practice
This script demonstrates how to use Azure Cognitive Services Text Analytics
to automatically detect the language of text documents.
"""

import os
from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential

def authenticate_client():
    """
    Authenticate the client using your Azure Text Analytics endpoint and key.
    """
    endpoint = "https://jobmatchlanguageservice.cognitiveservices.azure.com/"
    key = os.getenv("AZURE_LANGUAGE_KEY")  # Set this environment variable with your key

    if not key:
        raise ValueError("Please set the AZURE_LANGUAGE_KEY environment variable")

    ta_credential = AzureKeyCredential(key)
    text_analytics_client = TextAnalyticsClient(
        endpoint=endpoint,
        credential=ta_credential
    )
    return text_analytics_client

def language_detection_example(client):
    """
    Detect the language of various text documents.
    """
    documents = [
        "Hello, how are you today? I hope you're having a wonderful day!",
        "Bonjour, comment allez-vous aujourd'hui ? J'espère que vous passez une excellente journée !",
        "Hola, ¿cómo estás hoy? ¡Espero que estés teniendo un día maravilloso!",
        "Guten Tag, wie geht es Ihnen heute? Ich hoffe, Sie haben einen wundervollen Tag!",
        "Ciao, come stai oggi? Spero che tu stia passando una giornata meravigliosa!",
        "こんにちは、今日はお元気ですか？素晴らしい一日を過ごせますように！",
        "Здравствуйте, как вы сегодня? Надеюсь, у вас прекрасный день!",
        "Olá, como você está hoje? Espero que esteja tendo um dia maravilhoso!",
        "Merhaba, bugün nasılsınız? Umarım harika bir gün geçiriyorsunuzdur!",
        "안녕하세요, 오늘 어떻게 지내세요? 멋진 하루 되세요!"
    ]

    try:
        response = client.detect_language(documents=documents)
        result = [doc for doc in response if not doc.is_error]

        for idx, doc in enumerate(result):
            print(f"\nDocument {idx + 1}:")
            print(f"Text: {documents[idx]}")
            print(f"Detected Language: {doc.primary_language.name} ({doc.primary_language.iso6391_name})")
            print(f"Confidence Score: {doc.primary_language.confidence_score:.3f}")

    except Exception as err:
        print(f"Encountered exception: {err}")

def multilingual_content_analysis(client):
    """
    Analyze a mix of languages and show detailed results.
    """
    documents = [
        "The quick brown fox jumps over the lazy dog.",
        "El zorro marrón rápido salta sobre el perro perezoso.",
        "Le renard brun rapide saute par-dessus le chien paresseux.",
        "Der schnelle braune Fuchs springt über den faulen Hund.",
        "Il cane pigro è saltato dal veloce volpe marrone.",
        "Быстрая коричневая лиса прыгает через ленивую собаку.",
        "速い茶色の狐が怠け者の犬を飛び越える。",
        "빠른 갈색 여우가 게으른 개를 뛰어 넘는다.",
        "Hızlı kahverengi tilki tembel köpeğin üzerinden atlar.",
        "Arabic: الثعلب البني السريع يقفز فوق الكلب الكسول."
    ]

    try:
        print("\n" + "="*60)
        print("MULTILINGUAL CONTENT ANALYSIS")
        print("="*60)

        response = client.detect_language(documents=documents)
        result = [doc for doc in response if not doc.is_error]

        # Statistics
        language_counts = {}
        total_confidence = 0

        for idx, doc in enumerate(result):
            lang = doc.primary_language.name
            confidence = doc.primary_language.confidence_score

            if lang not in language_counts:
                language_counts[lang] = 0
            language_counts[lang] += 1
            total_confidence += confidence

            print(f"Document {idx + 1}: {lang} ({doc.primary_language.iso6391_name}) - Confidence: {confidence:.3f}")
            print(f"  Text: {documents[idx][:50]}...")

        print(f"\n" + "="*60)
        print("DETECTION STATISTICS:")
        print(f"Total documents processed: {len(result)}")
        print(f"Unique languages detected: {len(language_counts)}")
        print(f"Average confidence score: {total_confidence/len(result):.3f}")

        print("\nLanguage distribution:")
        for lang, count in sorted(language_counts.items(), key=lambda x: x[1], reverse=True):
            print(f"  {lang}: {count} documents")

    except Exception as err:
        print(f"Encountered exception: {err}")

def confidence_threshold_example(client):
    """
    Demonstrate how confidence scores work and when detection might be uncertain.
    """
    documents = [
        "Hello world",  # Very clear English
        "Hi",  # Short but clear English
        "Hallo",  # Could be German, Dutch, or Afrikaans
        "Bonjour",  # Clear French
        "Ciao",  # Could be Italian or other languages
        "Thanks",  # Clear English
        "Danke",  # Clear German
        "Merci",  # Clear French
        "Grazie",  # Clear Italian
        "XYZ123",  # Gibberish - should have low confidence
        "",  # Empty string
        "a"  # Single character
    ]

    try:
        print("\n" + "="*60)
        print("CONFIDENCE THRESHOLD ANALYSIS")
        print("="*60)

        response = client.detect_language(documents=documents)

        high_confidence = 0
        medium_confidence = 0
        low_confidence = 0

        for idx, doc in enumerate(response):
            if doc.is_error:
                print(f"Document {idx + 1}: Error - {doc.error}")
                continue

            confidence = doc.primary_language.confidence_score
            lang = doc.primary_language.name
            text = documents[idx] if idx < len(documents) else "N/A"

            if confidence >= 0.8:
                high_confidence += 1
                status = "HIGH"
            elif confidence >= 0.5:
                medium_confidence += 1
                status = "MEDIUM"
            else:
                low_confidence += 1
                status = "LOW"

            print(f"Document {idx + 1}: '{text}' -> {lang} ({confidence:.3f}) [{status}]")

        print(f"\n" + "="*60)
        print("CONFIDENCE DISTRIBUTION:")
        print(f"High confidence (≥0.8): {high_confidence}")
        print(f"Medium confidence (0.5-0.8): {medium_confidence}")
        print(f"Low confidence (<0.5): {low_confidence}")

    except Exception as err:
        print(f"Encountered exception: {err}")

def main():
    """
    Main function to run language detection examples.
    """
    print("Azure Text Analytics - Language Detection Demo")
    print("=" * 48)

    try:
        client = authenticate_client()
        language_detection_example(client)
        multilingual_content_analysis(client)
        confidence_threshold_example(client)
    except ValueError as e:
        print(f"Authentication error: {e}")
        print("Please make sure to set your AZURE_LANGUAGE_KEY environment variable.")
        print("You can find your key in the Azure portal under your Text Analytics resource > Keys and Endpoint.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
