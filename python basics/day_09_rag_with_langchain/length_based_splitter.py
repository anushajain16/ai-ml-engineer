from langchain_text_splitters import TextSplitter, CharacterTextSplitter

text = """Artificial Intelligence (AI) is transforming the way we interact with technology. 
Machine Learning is a subset of Artificial Intelligence that enables computers 
to learn from data and make predictions without being explicitly programmed.

Deep Learning is a further subset of Machine Learning that uses neural networks 
to process complex data such as images, audio, and text. Large Language Models 
(LLMs) like GPT use deep learning techniques to understand and generate human-like 
text.

In Generative AI applications, handling large amounts of text is an important 
task. Since language models have token limitations, we cannot always pass an 
entire document directly to them. This is where text splitting becomes useful.

Text splitting is the process of breaking large documents into smaller chunks. 
These chunks can then be processed individually. LangChain provides different 
text splitters, such as CharacterTextSplitter and RecursiveCharacterTextSplitter, 
to divide text based on characters, paragraphs, or other separators.

Text splitting is especially useful in Retrieval-Augmented Generation (RAG) 
applications. In RAG, documents are divided into chunks, converted into embeddings, 
and stored in a vector database. When a user asks a question, the system retrieves 
the most relevant chunks and provides them as context to the language model."""

splitter = CharacterTextSplitter(
    chunk_size=100,
    chunk_overlap = 7,
    separator=''
)

result = splitter.split_text(text)
print(result)