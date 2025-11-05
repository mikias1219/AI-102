"""
Azure Text Analytics - Sentiment Analysis Practice
This script demonstrates how to use Azure Cognitive Services Text Analytics
to analyze sentiment (positive, negative, neutral) in text.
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

def sentiment_analysis_example(client):
    """
    Analyze sentiment in a list of documents.
    """
    documents = [
        "I had the best day today! The weather was perfect and I got promoted.",
        "This product is terrible. It broke after one use and customer service was unhelpful.",
        "The meeting was okay. Nothing special happened.",
        "I love this new restaurant! The food is amazing and the service is excellent.",
        "The flight was delayed and the food was cold. Very disappointed.",
        "Working from home has its pros and cons. It's convenient but sometimes lonely."
    ]

    try:
        response = client.analyze_sentiment(documents=documents)
        result = [doc for doc in response if not doc.is_error]

        for idx, doc in enumerate(result):
            print(f"\nDocument {idx + 1}:")
            print(f"Text: {documents[idx]}")
            print(f"Overall Sentiment: {doc.sentiment}")
            print(f"Confidence Scores:")
            print(f"  Positive: {doc.confidence_scores.positive:.3f}")
            print(f"  Neutral: {doc.confidence_scores.neutral:.3f}")
            print(f"  Negative: {doc.confidence_scores.negative:.3f}")

            # Print sentence-level sentiment if available
            if doc.sentences:
                print("Sentence-level analysis:")
                for sentence_idx, sentence in enumerate(doc.sentences):
                    print(f"  Sentence {sentence_idx + 1}: '{sentence.text}' - {sentence.sentiment} "
                          f"(Pos: {sentence.confidence_scores.positive:.3f}, "
                          f"Neu: {sentence.confidence_scores.neutral:.3f}, "
                          f"Neg: {sentence.confidence_scores.negative:.3f})")

    except Exception as err:
        print(f"Encountered exception: {err}")

def main():
    """
    Main function to run sentiment analysis examples.
    """
    print("Azure Text Analytics - Sentiment Analysis Demo")
    print("=" * 50)

    try:
        client = authenticate_client()
        sentiment_analysis_example(client)
    except ValueError as e:
        print(f"Authentication error: {e}")
        print("Please make sure to set your AZURE_LANGUAGE_KEY environment variable.")
        print("You can find your key in the Azure portal under your Text Analytics resource > Keys and Endpoint.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
