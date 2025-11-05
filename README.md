# 🎓 Azure Text Analytics Exam Preparation - AI-102

Complete practice environment for Azure AI-102 certification focusing on Text Analytics language services.

## 🎯 AI-102 Exam Topics Covered

### ✅ Language Service Capabilities (5 Core Features)

1. **Sentiment Analysis** - Analyze positive/negative/neutral sentiment with confidence scores
2. **Key Phrase Extraction** - Extract important phrases and main topics from text
3. **Named Entity Recognition (NER)** - Identify persons, organizations, locations, dates
4. **Entity Linking** - Link entities to knowledge bases like Wikipedia
5. **Language Detection** - Automatically detect text language with confidence scores

### 🔧 Technical Concepts for Exam
- REST API authentication and endpoints
- Azure Cognitive Services architecture
- Error handling and batch processing
- Response parsing and confidence scoring
- Rate limits and service quotas

## Setup Instructions

### 1. Prerequisites

- Python 3.7 or higher
- Azure Text Analytics resource (you already have `jobmatchlanguageservice`)
- Azure Text Analytics API key

### 2. Install Required Packages

```bash
pip install azure-ai-textanalytics
```

### 3. Set Environment Variable

Set your Azure Text Analytics API key as an environment variable:

**Linux/Mac:**
```bash
export AZURE_LANGUAGE_KEY="your-api-key-here"
```

**Windows:**
```cmd
set AZURE_LANGUAGE_KEY=your-api-key-here
```

**Or create a .env file:**
```
AZURE_LANGUAGE_KEY=your-api-key-here
```

### 4. Get Your API Key

1. Go to the [Azure Portal](https://portal.azure.com)
2. Navigate to your `jobmatchlanguageservice` resource
3. Go to "Keys and Endpoint" section
4. Copy either Key 1 or Key 2

## File Descriptions

### sentiment_analysis.py
Demonstrates sentiment analysis with:
- Overall document sentiment (positive/negative/neutral)
- Confidence scores for each sentiment type
- Sentence-level sentiment analysis
- Batch processing examples

### key_phrase_extraction.py
Shows key phrase extraction with:
- Extraction of important phrases from documents
- Batch processing capabilities
- Statistics and summary information

### named_entity_recognition.py
Covers named entity recognition including:
- Person names, organizations, locations
- Entity categories and subcategories
- Confidence scores
- Various entity types (dates, numbers, etc.)

### entity_linking.py
Demonstrates entity linking with:
- Links to Wikipedia pages
- Knowledge base connections
- Entity disambiguation
- URL and description information

### language_detection.py
Shows language detection capabilities:
- Automatic language identification
- ISO language codes
- Confidence scores
- Multilingual content analysis
- Confidence threshold analysis

## Usage Examples

### Running Individual Files

```bash
python sentiment_analysis.py
python key_phrase_extraction.py
python named_entity_recognition.py
python entity_linking.py
python language_detection.py
```

### Sample Output

Each script will output detailed analysis results. For example, sentiment analysis shows:
```
Document 1:
Text: I had the best day today! The weather was perfect and I got promoted.
Overall Sentiment: positive
Confidence Scores:
  Positive: 0.99
  Neutral: 0.01
  Negative: 0.00
```

## API Limits and Quotas

Based on your service configuration:
- **Sentiment Analysis**: 1000 calls/minute
- **Key Phrase Extraction**: 1000 calls/minute
- **Entity Recognition**: 1000 calls/minute
- **Language Detection**: 1000 calls/minute
- **Monthly Quota**: 100,000 calls for workflow endpoints

## Error Handling

All scripts include proper error handling for:
- Authentication failures
- API rate limits
- Invalid input documents
- Network connectivity issues

## Troubleshooting

### Common Issues

1. **Authentication Error**: Make sure `AZURE_LANGUAGE_KEY` is set correctly
2. **Import Error**: Install required packages with `pip install azure-ai-textanalytics`
3. **Rate Limit Exceeded**: Wait a minute and retry (1000 calls/minute limit)
4. **Empty Results**: Check that documents contain analyzable text

### Testing Connectivity

Run this simple test to verify your setup:

```python
from azure.ai.textanalytics import TextAnalyticsClient
from azure.core.credentials import AzureKeyCredential
import os

endpoint = "https://jobmatchlanguageservice.cognitiveservices.azure.com/"
key = os.getenv("AZURE_LANGUAGE_KEY")

client = TextAnalyticsClient(endpoint=endpoint, credential=AzureKeyCredential(key))
response = client.detect_language(["Hello world"])
print(f"Language: {response[0].primary_language.name}")
```

## Next Steps

- Experiment with different types of text input
- Combine multiple analyses in a single application
- Explore advanced features like custom models (if available)
- Integrate with other Azure AI services

## Resources

- [Azure Text Analytics Documentation](https://docs.microsoft.com/en-us/azure/cognitive-services/text-analytics/)
- [Azure SDK for Python](https://github.com/Azure/azure-sdk-for-python/tree/main/sdk/textanalytics)
- [Language Service REST API](https://westus2.dev.cognitive.microsoft.com/docs/services/TextAnalytics-v3-1/)
