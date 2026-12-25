from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline
import os

os.environ['HF_HOME'] = 'D:/huggingface_cache'

# Create an instance of the ChatHuggingFace class
llm = HuggingFacePipeline.from_model_id(
    model_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",
    task="text-generation",
    pipeline_kwargs=dict(
        max_new_tokens=512,
        temperature= 0.7
    )
)   

model = ChatHuggingFace(llm=llm)

# taking input from the user
prompt = input("Enter your prompt: ")

result = model.invoke(prompt)

print(result.text)