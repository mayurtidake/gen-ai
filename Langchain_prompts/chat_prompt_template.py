from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import SystemMessage, HumanMessage
from dotenv import load_dotenv

load_dotenv()
model = ChatGoogleGenerativeAI(model='gemini-3.5-flash-lite')

chat_template = ChatPromptTemplate([
    ('system', 'Your are a helpfull {domain} expert'),
    ('human', 'Explain in simple words, what is {topic}')
])

prompt = chat_template.invoke({'domain':'cricket', 'topic':'Mayur'})

print(prompt)