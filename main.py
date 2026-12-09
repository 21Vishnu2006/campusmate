import os
import ollama
from dotenv import load_dotenv

load_dotenv()
MODEL = os.getenv("OLLAMA_MODEL", "llama3.2:1b")

messages = [{"role": "system", "content": "You are Campusmate, a helpful assistant for college student. Answer clearly and briefly."}]

while True:
    user_input = input("You: ")
    if user_input.lower() in ("exit", "quit"):
        break
    messages.append({"role": "user", "content": user_input})
    response = ollama.chat(model=MODEL, messages=messages)
    replay = response["message"]["content"]
    print("CampusMate:", replay)
    messages.append({"role": "assistant", "content":replay})
