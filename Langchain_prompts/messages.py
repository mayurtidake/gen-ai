from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

messages = [
    SystemMessage(content = 'You are an helpful assisstant'),
    HumanMessage(content='What is langchain?') 
]

result = model.invoke(messages)
messages.append(AIMessage(content=result.text))

print(messages)