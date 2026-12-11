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

from pydantic import BaseModel
class Ticket(BaseModel):
    name: str
    email: str
    phone_number: str

schema = Ticket.model_json_schema()
response_format={
    "type": "json_object"
}

system_prompt=f"""
    Extract the personal information from the ticket strictly based onn this schema: {schema}
"""

message_system = {
    "role": "system",
    "content": system_prompt
}

# model="llama-3.3-70b-versatile"
role="user"
text="Hello ,my name is John and I am a software engineer. I love coding and exploring new technologies. In my free time, I enjoy hiking and reading books. I am always eager to learn and improve my skills.my email is xyz@example.com and my phone number is 123-456-7890. I am currently working on a project that involves building a web application using Python and JavaScript. I am excited to see the final result and share it with others."
prompt=f"""This is a customer ticket. Please extract the personal information from this.{text}"""



message = {
    "role": role,
    "content": prompt
}

messages = [message_system, message]
response = client.chat.completions.create(model=model, messages=messages)

print(response.choices[0].message.content)

import json
raw_json=response.choices[0].message.content
data_file= json.loads(raw_json)
ticket=Ticket(**data_file)
print(ticket.name)

print(ticket.email)
print(ticket.phone_number)  
