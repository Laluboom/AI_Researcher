from langchain_ollama import OllamaLLM
from langchain_core.prompts import ChatPromptTemplate
import logging
import os

from ai_researcher.dependency_checks import DEFAULT_OLLAMA_MODEL

logging.basicConfig(level=logging.INFO,
                    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
                    handlers=[logging.FileHandler('scraper_main.log', mode='a'),
                              logging.StreamHandler()]
                    )
ScraperLogger = logging.getLogger('ScraperLogger')

template = (
    "You are tasked with extracting specific information from the following text content: {dom_content}. "
    "Please follow these instructions carefully: \n\n"
    "1. **Extract Information:** Only extract the information that directly matches the provided description: {parse_description}. "
    "2. **No Extra Content:** Do not include any additional text, comments, or explanations in your response. "
    "3. **Empty Response:** If no information matches the description, return an empty string ('')."
    "4. **Direct Data Only:** Your output should contain only the data that is explicitly requested, with no other text."
)

def _get_model():
    return OllamaLLM(
        model=os.getenv("OLLAMA_MODEL", DEFAULT_OLLAMA_MODEL),
        device="cuda",
    )

def parse_with_ollama(text_chunk, text_elaboration):
    prompt = ChatPromptTemplate.from_template(template)
    chain = prompt | _get_model()
    elaborated_text = []
    for i, chunk in enumerate(text_chunk, start=1):
        response = chain.invoke({"dom_content": chunk, "parse_description": text_elaboration})
        ScraperLogger.info(f"Elaboration {i} complete of {len(text_chunk)}")
        elaborated_text.append(response)
    return "\n".join(elaborated_text)
