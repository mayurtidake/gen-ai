from langchain_openai import ChatOpenAI
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

# Create an instance of the ChatOpenAI class
chat_model = ChatOpenAI(model='gpt-4.1-mini')

# taking input from the user
prompt = input("Enter your prompt: ")

result = chat_model.invoke(prompt)

print(result.content)