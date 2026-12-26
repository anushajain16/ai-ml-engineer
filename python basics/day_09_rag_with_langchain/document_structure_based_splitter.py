from langchain_text_splitters import RecursiveCharacterTextSplitter, Language

text = """
# Artificial Intelligence

Artificial Intelligence enables machines to perform tasks
that normally require human intelligence.

## Machine Learning

Machine Learning allows computers to learn from data.

### Supervised Learning

Supervised learning uses labeled datasets to train models.

### Unsupervised Learning

Unsupervised learning identifies patterns in unlabeled data.

## Deep Learning

Deep Learning uses neural networks to learn complex patterns.

### Neural Networks

Neural networks are inspired by the human brain.
They consist of interconnected layers of neurons.

# Generative AI

Generative AI creates new content such as text, images,
audio, and code.

## Large Language Models

LLMs are trained on large amounts of text data.

## Retrieval Augmented Generation

RAG combines information retrieval with language models.
It retrieves relevant documents before generating an answer.
"""

splitter = RecursiveCharacterTextSplitter.from_language(
    language = Language.MARKDOWN,
    chunk_size = 200,
    chunk_overlap = 0
)

result = splitter.split_text(text)

print(result)