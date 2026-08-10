import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

groq_api_key = os.getenv("GROQ_API_KEY")

if not groq_api_key:
    raise ValueError("Api key of groq is missing ....")

client = Groq(api_key=groq_api_key)
model = "llama-3.3-70b-versatile"

prompt1 = "hi"
prompt2 = "what is photsynthesis ?"
prompt3 = "who is virat kohli ? "
temperature = 0

prompts = [prompt1, prompt2, prompt3]

for prompt in prompts:

    messages = [
        {
            "role": "user",
            "content": prompt
        }
    ]

    response = client.chat.completions.create(
        model=model,
        messages=messages,
        temperature=temperature,
        max_tokens = 100
    )

    print("Prompt:", prompt)
    print("Response:", response.choices[0].message.content)
    print("Prompt tokens:", response.usage.prompt_tokens)
    print("Completion tokens:", response.usage.completion_tokens)
    print("Total tokens:", response.usage.total_tokens)
    print("Finish reason : ", response.choices[0].finish_reason)
    print("-" * 40)

