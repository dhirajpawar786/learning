import os
from pathlib import Path
from dotenv import load_dotenv
from groq import Groq
from time import sleep
import re

load_dotenv()
my_api_key = os.getenv("GROQ_API_KEY")

if not my_api_key:
    raise ValueError("GROQ_API_KEY environment variable is not set.")

client = Groq(api_key=my_api_key)
model="openai/gpt-oss-120b" 

def get_product_price(product):
    product = product.lower().strip()
    
    if product == "iphone 17":
        return 1000
    elif product == "iphone 15":
        return 500
    else:
        return 0

def calculator(expression):
    try:
        result = eval(expression)
    except:
        return "Error in calculation"

tools = {
    "get_product_price": get_product_price,
    "calculator": calculator
}
system_prompt = """
You are a shopping assistant.

You have these tools:

get_product_price(product)
calculator(expression)

IMPORTANT: When you need to use a tool, you must follow this format:

Action: get_product_price("iphone 17")
Action: calculator("5000 - 1000")

Never write:
get_product_price(product = "iphone 17")

Never write:
calculator(expression = "5000 - 1000")

Follow these rules:

1.Decide what you need to do next.
2. Call Only tool at a time.
3.After writing an action, STOP immediately.
4.Never guess or invent tool result.
5. wait until you receive an observation.
6. Then decide your next action.
7. When the task is complete, provide the final answer.

Format:

Thought: what you need to do
Action: tool_name(arguments)


When finished:

Final Answer: your answer 
"""

def run_agent(question):
    messages = [
        {
            "role": "system",
            "content": system_prompt
        },
        {
            "role": "user",
            "content": question
        }
    ]

    for step in range(5):
        print("--------------------------------")
        print(f"Step {step + 1}:")
        print("--------------------------------")

        response = client.chat.completions.create(
            model=model,
            messages=messages
        )

        answer = response.choices[0].message.content
        print(answer)

        if "Final Answer:" in answer:
            break

        match = re.search(
            r"Action:\s*(\w+)\((.*?)\)",
            answer
        )

        if match:
            tool_name = match.group(1)
            tool_input = match.group(2)

            tool_input = tool_input.strip()
            tool_input = tool_input.strip('"')

            if tool_name in tools:
                tool = tools[tool_name]
                observation = tool(tool_input)
            else:
                observation = "tool not found"

            print(f"Observation: {observation}")

            messages.append({
                "role": "assistant",
                "content": answer
            })

            messages.append({
                "role": "user",
                "content": f"Observation: {observation}"
            })
            sleep(5)



prompt = """
I Have 5000 rupees. What is the price of an iphone 17?
and how much money will I have left after buying it?
"""

run_agent(prompt)