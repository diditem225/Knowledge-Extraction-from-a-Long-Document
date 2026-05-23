# Longform Document Analyzer

Analyze documents by splitting them into chunks, extracting key facts, and generating summaries using AI.

## 🎯 Features

- ✅ **Document Splitting** - Fixed-size chunks with overlap
- ✅ **Key Facts Extraction** - Dates, places, people, numbers, events
- ✅ **Summary Generation** - Concise 2-3 sentence summaries
- ✅ **JSON Output** - Structured analysis results

## 🚀 Quick Start

```bash
cd 8
pip install -r requirements.txt
python document_analyzer.py
```

## 📋 What It Does

The analyzer processes documents in three steps:

### 1. Document Splitting
Splits long documents into manageable chunks using fixed-size splitting with overlap to maintain context.

### 2. Key Facts Extraction
Extracts and organizes facts by category:
- **Dates**: Important years and time periods
- **Places**: Locations and geographical references
- **People**: Names of individuals and organizations
- **Numbers**: Statistics and significant figures
- **Events**: Important milestones and occurrences

### 3. Summary Generation
Creates a concise 2-3 sentence summary capturing the main points.

## 📋 Example Output

```
LONGFORM DOCUMENT ANALYZER
================================================================================

ORIGINAL DOCUMENT:
--------------------------------------------------------------------------------
The Eiffel Tower, located in Paris, France, was constructed between 1887 and 
1889 as the entrance arch to the 1889 World's Fair. It was designed by Gustave 
Eiffel's engineering company and initially faced criticism from artists and 
intellectuals who considered it an eyesore. Today, the Eiffel Tower is one of 
the most visited monuments in the world, attracting over 7 million visitors 
annually. In 2015, special lighting systems were added to enhance its nighttime 
appearance and improve energy efficiency.

================================================================================
STEP 1: SPLITTING DOCUMENT
================================================================================
Document split into 3 chunks

Chunk 1:
  The Eiffel Tower, located in Paris, France, was constructed between 1887...

Chunk 2:
  ...1889 as the entrance arch to the 1889 World's Fair. It was designed...

Chunk 3:
  ...by Gustave Eiffel's engineering company and initially faced criticism...

================================================================================
STEP 2: EXTRACTING KEY FACTS
================================================================================
KEY FACTS:
--------------------------------------------------------------------------------

DATES:
  • 1887-1889 (construction period)
  • 1889 (World's Fair)
  • 2015 (lighting system upgrade)

PLACES:
  • Paris, France

PEOPLE:
  • Gustave Eiffel

NUMBERS:
  • Over 7 million visitors annually

EVENTS:
  • Construction as entrance arch to 1889 World's Fair
  • Initial criticism from artists and intellectuals
  • Addition of special lighting systems in 2015

================================================================================
STEP 3: DOCUMENT SUMMARY
================================================================================
The Eiffel Tower was built in Paris between 1887-1889 for the World's Fair, 
designed by Gustave Eiffel's company despite initial criticism. It has become 
one of the world's most visited monuments with over 7 million annual visitors, 
and received lighting upgrades in 2015 for improved appearance and efficiency.

================================================================================
✅ Analysis saved to: analysis_output.json
================================================================================
```

## 📤 JSON Output Structure

```json
{
  "original_document": "The Eiffel Tower, located in Paris...",
  "chunks": [
    "The Eiffel Tower, located in Paris, France...",
    "...1889 as the entrance arch to the 1889 World's Fair...",
    "...by Gustave Eiffel's engineering company..."
  ],
  "analysis": {
    "key_facts": {
      "dates": ["1887-1889", "1889", "2015"],
      "places": ["Paris, France"],
      "people": ["Gustave Eiffel"],
      "numbers": ["Over 7 million visitors annually"],
      "events": [
        "Construction as entrance arch to 1889 World's Fair",
        "Initial criticism from artists and intellectuals",
        "Addition of special lighting systems in 2015"
      ]
    },
    "summary": "The Eiffel Tower was built in Paris between 1887-1889..."
  }
}
```

## 🛠️ How It Works

### Document Splitting Strategy
Uses **fixed-size splitting** with overlap:
- Chunk size: 50 words
- Overlap: 10 words
- Maintains context between chunks

```python
def split_document(text, chunk_size=200, overlap=50):
    words = text.split()
    chunks = []
    
    for i in range(0, len(words), chunk_size - overlap):
        chunk = ' '.join(words[i:i + chunk_size])
        chunks.append(chunk)
    
    return chunks
```

### AI-Powered Extraction
Uses Groq AI (llama-3.3-70b-versatile) with structured prompts to extract facts and generate summaries.

### Pydantic Validation
Ensures output matches expected structure with proper data types.

## 💡 Use Cases

- **Research**: Extract key information from academic papers
- **Content Analysis**: Analyze articles and reports
- **Document Summarization**: Quick summaries of long documents
- **Information Extraction**: Build structured datasets from text
- **Knowledge Management**: Organize document insights

## 🛠️ Technical Details

### Dependencies
```
langchain-core      # LLM orchestration
langchain-groq      # Groq AI integration
pydantic           # Data validation
python-dotenv      # Environment variables
```

### Environment Setup
Create `.env` file with your Groq API key:
```
GROQ_API_KEY=your_api_key_here
```

## 🎓 Splitting Strategies

The current implementation uses **fixed-size splitting**, but can be extended:

### 1. Fixed-Size (Current)
- Splits by word count
- Maintains overlap for context
- Simple and predictable

### 2. Semantic Splitting (Future)
- Split by meaning/topics
- Uses embeddings
- Better context preservation

### 3. Metadata-Based (Future)
- Split by document structure
- Headers, paragraphs, sections
- Preserves logical boundaries

## 🔧 Customization

### Change Chunk Size
```python
chunks = split_document(document_text, chunk_size=100, overlap=20)
```

### Add Custom Fact Categories
```python
class DocumentAnalysis(BaseModel):
    key_facts: dict = Field(...)
    summary: str = Field(...)
    sentiment: str = Field(...)  # Add new field
```

### Process Your Own Documents
```python
with open("your_document.txt", 'r') as f:
    document = f.read()

analyze_document(document)
```

---

**Built with LangChain + Groq AI + Pydantic 🚀**
