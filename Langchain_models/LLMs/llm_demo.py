# from langchain_openai import OpenAI
# from dotenv import load_dotenv

# load_dotenv()  # Load environment variables from .env file

# llm = OpenAI(model='gpt-4.1-mini') # object of OpenAI

# result  = llm.invoke("Hello, what is the capital of India?")

# print(result)/

from langchain_ollama import OllamaLLM

# Create an instance of the OllamaLLM class
llm = OllamaLLM(model="qwen2.5-coder:7b", temperature=0.7, max_tokens=512)

# taking input from the user
prompt = input("Enter your prompt: ")

while(prompt.lower() != "exit"):
    # send a prompt to the model and get the response
    result = llm.invoke(prompt)

    print(result)

    # taking input from the user again
    prompt = input("User : ")