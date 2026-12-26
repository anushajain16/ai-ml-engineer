from pathlib import Path

from langchain_community.document_loaders import TextLoader
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv

load_dotenv()
model = ChatGoogleGenerativeAI(model="gemini-3.5-flash-lite")

parser = StrOutputParser()

prompt = PromptTemplate(
    template="Explain the summary of this poem:\n\n{poem}",
    input_variables=['poem']
)

poem_path = Path(__file__).resolve().with_name('poem.txt')
loader = TextLoader(poem_path, encoding='utf-8')

docs = loader.load()

print(type(docs))
print(docs[0].page_content)

chain = prompt | model | parser

print(chain.invoke({'poem':docs[0].page_content}))
