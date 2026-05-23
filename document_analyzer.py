from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from pydantic import BaseModel, Field
from dotenv import load_dotenv
import json

load_dotenv()


class DocumentAnalysis(BaseModel):
    key_facts: dict = Field(..., description="Extracted key facts organized by category")
    summary: str = Field(..., description="Short summary of the document")


def split_document(text, chunk_size=200, overlap=50):
    words = text.split()
    chunks = []
    
    for i in range(0, len(words), chunk_size - overlap):
        chunk = ' '.join(words[i:i + chunk_size])
        chunks.append(chunk)
        
        if i + chunk_size >= len(words):
            break
    
    return chunks


def extract_facts(text, llm):
    parser = JsonOutputParser(pydantic_object=DocumentAnalysis)
    
    prompt = PromptTemplate(
        template="""Analyze the following document and extract key information.

Extract key facts organized by these categories:
- dates: Important dates and years
- places: Locations mentioned
- people: Names of people or organizations
- numbers: Significant numbers and statistics
- events: Important events or milestones

Also provide a short summary (2-3 sentences) of the document.

Return the result in JSON format:
{format_instructions}

Document:
{document}
""",
        input_variables=["document"],
        partial_variables={"format_instructions": parser.get_format_instructions()}
    )
    
    chain = prompt | llm | parser
    result = chain.invoke({"document": text})
    
    return result


def analyze_document(document_text):
    print("=" * 80)
    print("LONGFORM DOCUMENT ANALYZER")
    print("=" * 80)
    print()
    
    print("ORIGINAL DOCUMENT:")
    print("-" * 80)
    print(document_text)
    print()
    
    print("=" * 80)
    print("STEP 1: SPLITTING DOCUMENT")
    print("=" * 80)
    chunks = split_document(document_text, chunk_size=50, overlap=10)
    print(f"Document split into {len(chunks)} chunks")
    print()
    
    for i, chunk in enumerate(chunks, 1):
        print(f"Chunk {i}:")
        print(f"  {chunk}")
        print()
    
    print("=" * 80)
    print("STEP 2: EXTRACTING KEY FACTS")
    print("=" * 80)
    
    llm = ChatGroq(model="llama-3.3-70b-versatile", temperature=0)
    analysis = extract_facts(document_text, llm)
    
    print("KEY FACTS:")
    print("-" * 80)
    for category, facts in analysis['key_facts'].items():
        print(f"\n{category.upper()}:")
        if isinstance(facts, list):
            for fact in facts:
                print(f"  • {fact}")
        else:
            print(f"  • {facts}")
    
    print()
    print("=" * 80)
    print("STEP 3: DOCUMENT SUMMARY")
    print("=" * 80)
    print(analysis['summary'])
    print()
    
    output = {
        "original_document": document_text,
        "chunks": chunks,
        "analysis": analysis
    }
    
    with open("analysis_output.json", 'w') as f:
        json.dump(output, f, indent=2)
    
    print("=" * 80)
    print("✅ Analysis saved to: analysis_output.json")
    print("=" * 80)


def main():
    document = """The Eiffel Tower, located in Paris, France, was constructed between 1887 and 1889 as the entrance arch to the 1889 World's Fair. It was designed by Gustave Eiffel's engineering company and initially faced criticism from artists and intellectuals who considered it an eyesore. Today, the Eiffel Tower is one of the most visited monuments in the world, attracting over 7 million visitors annually. In 2015, special lighting systems were added to enhance its nighttime appearance and improve energy efficiency."""
    
    analyze_document(document)


if __name__ == "__main__":
    main()
