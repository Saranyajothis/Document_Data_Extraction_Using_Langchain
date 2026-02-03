import os
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import PydanticOutputParser
from langchain_core.runnables import RunnablePassthrough
from models import DocumentExtraction
from config import GOOGLE_API_KEY, OPENAI_API_KEY


# --- LLMs ---

openai = ChatOpenAI(
    model="gpt-4o",
    temperature=0.0,
    openai_api_key=OPENAI_API_KEY,
)

gemini = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    google_api_key=GOOGLE_API_KEY,
    temperature=0.0,
)



# --- Parser ---
parser = PydanticOutputParser(pydantic_object=DocumentExtraction)

# --- Prompt ---
prompt = ChatPromptTemplate.from_template(
    """You are an expert document data extractor.
Extract the following fields from the order form text below.
Dates must be in mm-dd-yyyy format.
Payment terms must be in "Net xx" format.
Customer signature is True if there is a signature, False otherwise.

For special_terms_burst:
- If the text mentions a percentage (e.g., "15% additional workloads"), extract only the percentage and time unit, like "15% annually".
- If no percentage is mentioned, leave it empty.

For special_terms_tam:
- Set to True if the text mentions a "technical account manager" or similar role.
- Set to False otherwise.
Instructions:
{format_instructions}

Document text:
{text}"""
).partial(format_instructions=parser.get_format_instructions())

# --- Chain ---
chain = (
    {"text": RunnablePassthrough()}
    | prompt
    | gemini
    | parser
)


def try_gemini(text: str, doc_type: str = "order_form"):
    try:
        return chain.invoke(text)
    except Exception as e:
        print(f"Extraction failed: {e}; falling back to OpenAI")
        fallback_chain = (
            {"text": RunnablePassthrough()}
            | prompt
            | openai
            | parser
        )
        return fallback_chain.invoke(text)

