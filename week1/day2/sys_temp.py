import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

client = Groq(api_key=my_api_key)
model="openai/gpt-oss-120b"
# model="llama-3.3-70b-versatile"
role="user"
prompt="suggest 5 names for a new brand of smart phones"

message_system = {
    "role": "system",
    "content": "You are a branding expert"
}

message = {
    "role": role,
    "content": prompt
}

messages = [message_system, message]
response = client.chat.completions.create(model=model, messages=messages,temperature = 2)
#print(response)
print("############________-------######")
print(response.choices[0].message.content)