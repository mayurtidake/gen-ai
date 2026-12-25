from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(model_name='sentence-transformers/all-MiniLM-L6-v2')

documents = [
    "India is in South Asia. It is the seventh-largest country by land area, the second-most populous country, and the most populous democracy in the world.",
    "The capital of India is New Delhi. The country is known for its diverse culture",
    "India has a rich history that dates back thousands of years. It was home to one of the world's oldest civilizations, the Indus Valley Civilization.",
]

embedding = embeddings.embed_documents(documents)

print("Embedding:")
print(str(embedding))