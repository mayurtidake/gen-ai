from langchain_openai import OpenAIEmbeddings
from sklearn.metrics.pairwise import cosine_similarity
from dotenv import load_dotenv
import numpy as np

load_dotenv()  # Load environment variables from .env file

embeddings = OpenAIEmbeddings(model='text-embedding-3-large', dimensions=320)

documents = [
    "India is in South Asia. It is the seventh-largest country by land area, the second-most populous country, and the most populous democracy in the world.",
    "America is a country in North America. It is the third-largest country by land area, and the third-most populous country in the world.",
    "Australia is a country and continent surrounded by the Indian and Pacific oceans. It is the sixth-largest country by land area, and the 55th-most populous country in the world.",
    "Canada is a country in North America. It is the second-largest country by land area, and the 39th-most populous country in the world.",
    "Japan is an island country in East Asia. It is the 62nd-largest country by land area, and the 11th-most populous country in the world.",
    "Germany is a country in Central Europe. It is the 63rd-largest country by land area, and the 19th-most populous country in the world.",
    ]

# Generate embeddings for the documents
doc_embedding = embeddings.embed_documents(documents)

query = input("Enter your query: ")

query_embedding = embeddings.embed_query(query)

# Calculate cosine similarity between the query embedding and document embeddings

scores = cosine_similarity([query_embedding], doc_embedding)[0]
index_of_most_similar_doc = np.argmax(scores)
print("Most similar document:", documents[index_of_most_similar_doc])
print("Cosine Similarity:")
print(index_of_most_similar_doc, scores[index_of_most_similar_doc])