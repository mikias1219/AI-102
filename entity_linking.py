"""
Azure Text Analytics - Entity Linking Practice
This script demonstrates how to use Azure Cognitive Services Text Analytics
to link named entities to their corresponding Wikipedia pages and knowledge base entries.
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

def entity_linking_example(client):
    """
    Link entities in documents to their Wikipedia pages and knowledge base entries.
    """
    documents = [
        "Albert Einstein was a German-born theoretical physicist who developed the theory of relativity.",
        "Paris is the capital and most populous city of France, located in northern France.",
        "Microsoft was founded by Bill Gates and Paul Allen in 1975.",
        "The Amazon rainforest is the largest rainforest on Earth, covering much of northern South America.",
        "Shakespeare wrote many famous plays including Romeo and Juliet and Hamlet."
    ]

    try:
        response = client.recognize_linked_entities(documents=documents)
        result = [doc for doc in response if not doc.is_error]

        for idx, doc in enumerate(result):
            print(f"\nDocument {idx + 1}:")
            print(f"Text: {documents[idx]}")
            print("Linked Entities:")

            if not doc.entities:
                print("  No linked entities found.")
            else:
                for entity in doc.entities:
                    print(f"\n  Entity: {entity.name}")
                    print(f"  Matches: {', '.join([match.text for match in entity.matches])}")
                    print(f"  Language: {entity.language}")
                    print(f"  Data Source: {entity.data_source}")
                    print(f"  URL: {entity.url}")
                    if entity.description:
                        print(f"  Description: {entity.description[:100]}...")

                    # Show confidence scores for matches
                    for match in entity.matches:
                        print(f"    Match confidence: {match.confidence_score:.3f} (offset: {match.offset}, length: {match.length})")

    except Exception as err:
        print(f"Encountered exception: {err}")

def wikipedia_linking_focused_example(client):
    """
    Focus on examples that are likely to have strong Wikipedia links.
    """
    documents = [
        "Barack Obama served as the 44th President of the United States from 2009 to 2017.",
        "The Eiffel Tower is an iron lattice tower located on the Champ de Mars in Paris, France.",
        "Google LLC is an American multinational technology company that specializes in Internet-related services.",
        "The Great Wall of China is a series of fortifications built along the historical northern borders of China.",
        "Leonardo da Vinci was an Italian polymath of the High Renaissance who was active as a painter, draughtsman, engineer, scientist, theorist, and architect."
    ]

    try:
        print("\n" + "="*70)
        print("WIKIPEDIA LINKING FOCUSED EXAMPLE")
        print("="*70)

        response = client.recognize_linked_entities(documents=documents)
        result = [doc for doc in response if not doc.is_error]

        total_entities = 0
        wikipedia_links = 0

        for idx, doc in enumerate(result):
            print(f"\nDocument {idx + 1}:")
            print(f"Text: {documents[idx][:80]}...")

            if doc.entities:
                for entity in doc.entities:
                    total_entities += 1
                    if "wikipedia" in entity.url.lower():
                        wikipedia_links += 1
                        print(f"  ✓ {entity.name} -> {entity.url}")
                        if entity.description:
                            print(f"    Description: {entity.description[:80]}...")
                    else:
                        print(f"  - {entity.name} -> {entity.url} (non-Wikipedia)")

        print(f"\n" + "="*70)
        print("LINKING SUMMARY:")
        print(f"Total entities found: {total_entities}")
        print(f"Wikipedia links: {wikipedia_links}")
        print(f"{wikipedia_links/total_entities:.1%} had Wikipedia links")

    except Exception as err:
        print(f"Encountered exception: {err}")

def main():
    """
    Main function to run entity linking examples.
    """
    print("Azure Text Analytics - Entity Linking Demo")
    print("=" * 45)

    try:
        client = authenticate_client()
        entity_linking_example(client)
        wikipedia_linking_focused_example(client)
    except ValueError as e:
        print(f"Authentication error: {e}")
        print("Please make sure to set your AZURE_LANGUAGE_KEY environment variable.")
        print("You can find your key in the Azure portal under your Text Analytics resource > Keys and Endpoint.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
