"""
Azure Text Analytics - Key Phrase Extraction Practice
This script demonstrates how to use Azure Cognitive Services Text Analytics
to extract key phrases from text documents.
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

def key_phrase_extraction_example(client):
    """
    Extract key phrases from a list of documents.
    """
    documents = [
        "Microsoft was founded by Bill Gates and Paul Allen on April 4, 1975. The company is headquartered in Redmond, Washington.",
        "Machine learning is a subset of artificial intelligence that enables computers to learn without being explicitly programmed. It uses algorithms and statistical models to find patterns in data.",
        "The COVID-19 pandemic has significantly impacted global economies, healthcare systems, and daily life worldwide. Governments implemented various measures to contain the spread of the virus.",
        "Python is a high-level programming language known for its simplicity and readability. It's widely used for web development, data science, and automation tasks.",
        "Climate change refers to long-term shifts in temperature and weather patterns. It is largely driven by human activities such as burning fossil fuels and deforestation.",
        "The Internet of Things (IoT) connects physical devices to the internet, allowing them to collect and exchange data. This technology has applications in smart homes, healthcare, and industrial automation."
    ]

    try:
        response = client.extract_key_phrases(documents=documents)
        result = [doc for doc in response if not doc.is_error]

        for idx, doc in enumerate(result):
            print(f"\nDocument {idx + 1}:")
            print(f"Text: {documents[idx]}")
            print(f"Key Phrases: {', '.join(doc.key_phrases)}")
            print(f"Number of key phrases: {len(doc.key_phrases)}")

    except Exception as err:
        print(f"Encountered exception: {err}")

def batch_processing_example(client):
    """
    Example of processing a larger batch of documents with key phrase extraction.
    """
    documents = [
        "Natural language processing combines computational linguistics with statistical and machine learning models.",
        "Data science involves extracting insights from structured and unstructured data using various techniques.",
        "Cloud computing provides on-demand access to computing resources over the internet.",
        "Cybersecurity focuses on protecting computer systems and networks from digital attacks.",
        "Blockchain technology creates decentralized, distributed ledgers for secure transactions.",
        "Quantum computing uses quantum mechanics principles to perform complex calculations.",
        "Augmented reality overlays digital information onto the real world through devices like smartphones.",
        "Big data analytics processes large volumes of data to uncover hidden patterns and correlations.",
        "DevOps combines software development and IT operations to improve deployment frequency.",
        "Artificial neural networks are computing systems inspired by biological neural networks."
    ]

    try:
        print("\n" + "="*60)
        print("BATCH PROCESSING EXAMPLE")
        print("="*60)

        response = client.extract_key_phrases(documents=documents)

        successful_docs = 0
        total_key_phrases = 0

        for idx, doc in enumerate(response):
            if doc.is_error:
                print(f"Document {idx + 1} has an error: {doc.error}")
            else:
                successful_docs += 1
                total_key_phrases += len(doc.key_phrases)
                print(f"Document {idx + 1}: {len(doc.key_phrases)} key phrases found")

        print(f"\nBatch Summary:")
        print(f"Total documents processed: {len(documents)}")
        print(f"Successful documents: {successful_docs}")
        print(f"Total key phrases extracted: {total_key_phrases}")
        print(".2f")

    except Exception as err:
        print(f"Encountered exception: {err}")

def main():
    """
    Main function to run key phrase extraction examples.
    """
    print("Azure Text Analytics - Key Phrase Extraction Demo")
    print("=" * 55)

    try:
        client = authenticate_client()
        key_phrase_extraction_example(client)
        batch_processing_example(client)
    except ValueError as e:
        print(f"Authentication error: {e}")
        print("Please make sure to set your AZURE_LANGUAGE_KEY environment variable.")
        print("You can find your key in the Azure portal under your Text Analytics resource > Keys and Endpoint.")
    except Exception as e:
        print(f"An error occurred: {e}")

if __name__ == "__main__":
    main()
