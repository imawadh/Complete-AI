import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
groq_api_key = os.getenv("GROQ_API_KEY")

if not groq_api_key:
    raise ValueError("GROQ_API_KEY is not set in the environment variables.")

client = Groq(api_key=groq_api_key)
model = "llama-3.3-70b-versatile"
prompt = "Who is Virat Kohli?"
temperature = 0

message = {
    "role": "user",
    "content": prompt
}

messages = [
    {
        "role": "system",
        "content": "You are my strict hr."
    },
    {
        "role": "user",
        "content": "I love you."
    }
]

response = client.chat.completions.create(model=model, messages=messages)



# print("Response:" , response)  
print(response.choices[0].message.content)

