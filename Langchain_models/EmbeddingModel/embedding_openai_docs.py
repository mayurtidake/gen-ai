# this is how we can find the emmbeddings of multiple docs together using the openai embeddings api
from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

# Create an instance of the OpenAIEmbeddings class
embeddings = OpenAIEmbeddings(model='text-embedding-3-large', dimensions=32)

documents = [
    "India is in South Asia. It is the seventh-largest country by land area, the second-most populous country, and the most populous democracy in the world.",
    "The capital of India is New Delhi. The country is known for its diverse culture",
    "India has a rich history that dates back thousands of years. It was home to one of the world's oldest civilizations, the Indus Valley Civilization.",
]

embedding = embeddings.embed_documents(documents)

print("Embeddings:")
print(str(embedding))