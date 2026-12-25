from langchain_openai import OpenAIEmbeddings
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

# Create an instance of the OpenAIEmbeddings class
embeddings = OpenAIEmbeddings(model='text-embedding-3-large', dimensions=32)

sentences = input("Enter: ")

# Generate embeddings for the input sentences
vectors = embeddings.embed_query(sentences)

print("Embeddings:")
print(str(vectors))