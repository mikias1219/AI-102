"""
Azure Text Analytics - Named Entity Recognition (NER) Practice
This script demonstrates how to use Azure Cognitive Services Text Analytics
to recognize and extract named entities from text (persons, organizations, locations, etc.)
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

def named_entity_recognition_example(client):
    """
    Recognize named entities in a list of documents.
    """
    documents = [
        "Microsoft Corporation was founded by Bill Gates and Paul Allen in Seattle, Washington in 1975.",
        "Albert Einstein was born in Ulm, Germany in 1879 and later moved to Princeton, New Jersey.",
        "The United Nations headquarters is located in New York City, and the organization was established in 1945.",
        "Tesla Inc. CEO Elon Musk announced that the company will build a new factory in Austin, Texas.",
        "Apple Inc. was founded by Steve Jobs, Steve Wozniak, and Ronald Wayne in Cupertino, California in 1976."
    ]

    try:
        response = client.recognize_entities(documents=documents)
        result = [doc for doc in response if not doc.is_error]

        for idx, doc in enumerate(result):
            print(f"\nDocument {idx + 1}:")
            print(f"Text: {documents[idx]}")
            print("Named Entities:")

            if not doc.entities:
                print("  No entities found.")
            else:
                for entity in doc.entities:
                    print(f"  - {entity.text} ({entity.category}: {entity.subcategory if entity.subcategory else 'N/A'}) - Confidence: {entity.confidence_score:.3f}")

    except Exception as err:
        print(f"Encountered exception: {err}")

def entity_categories_overview(client):
    """
    Demonstrate different types of entities that can be recognized.
    """
    documents = [
        "John Smith works at Google in San Francisco and earns $150,000 annually.",
        "The meeting is scheduled for March 15, 2024 at 2:30 PM in Conference Room A.",
        "Dr. Sarah Johnson from Harvard Medical School published a paper in the New England Journal of Medicine.",
        "Flight AA123 from Los Angeles to New York departs at 10:00 AM and arrives at 6:00 PM.",
        "President Biden addressed the nation from the White House about climate change initiatives."
    ]

    try:
        print("\n" + "="*70)
        print("ENTITY CATEGORIES OVERVIEW")
        print("="*70)

        response = client.recognize_entities(documents=documents)
        result = [doc for doc in response if not doc.is_error]

        # Collect all unique entity categories
        categories = {}
        total_entities = 0

        for idx, doc in enumerate(result):
            print(f"\nDocument {idx + 1}: {documents[idx][:60]}...")
            if doc.entities:
                for entity in doc.entities:
                    category = entity.category
                    if category not in categories:
                        categories[category] = []
                    categories[category].append(entity.text)
                    total_entities += 1

                    print(f"  {entity.text} -> {category} ({entity.confidence_score:.3f})")

        print(f"\n" + "="*70)
        print("SUMMARY OF ENTITY CATEGORIES FOUND:")
        print(f"Total entities recognized: {total_entities}")
        for category, entities in categories.items():
            print(f"{category}: {len(set(entities))} unique entities")
            print(f"  Examples: {', '.join(list(set(entities))[:3])}")

    except Exception as err:
        print(f"Encountered exception: {err}")

def main():
    """
    Main function to run named entity recognition examples.
    """
    print("Azure Text Analytics - Named Entity Recognition Demo")
    print("=" * 58)

    try:
        client = authenticate_client()
        named_entity_recognition_example(client)
        entity_categories_overview(client)
    except ValueError as e:
        print(f"Authentication error: {e}")
        print("Please make sure to set your AZURE_LANGUAGE_KEY environment variable.")
        print("You can find your key in the Azure portal under your Text Analytics resource > Keys and Endpoint.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
