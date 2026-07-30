import os 
from  pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")

if not groq_api_key:
    raise ValueError("GROQ_API_KEY is not set in the environment variables.")

client = Groq(api_key=groq_api_key)

model = "llama-3.3-70b-versatile"
role = "user"
prompt = "Who is Virat Kohli?"

message = {
    "role": role,
    "content": prompt
}

messages = [message]

response = client.chat.completions.create(model=model, messages=messages)
# print(response)

for choice in response.choices:
    print(f"Role: {choice.message.role}")
    print(f"Content: {choice.message.content}")