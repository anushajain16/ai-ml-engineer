from langchain_text_splitters import RecursiveCharacterTextSplitter

text = """
My name is Anusha
I am 22 years old

I live in Gurgaon
How are you
"""

splitter = RecursiveCharacterTextSplitter(
    chunk_size=10,
    chunk_overlap=0
)

result = splitter.split_text(text)
print(result)