import os
import google.generativeai as geneai
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

# Check if API key exists
if not api_key:
    raise ValueError("Gemini API key not found. Please check your .env file.")

# Configure Gemini API with the key
geneai.configure(api_key=api_key)

# Initialize the model
model = geneai.GenerativeModel("gemini-1.5-flash")  # Make sure the model name is correct

# Agent name and instructions
agent_name = "Fiza Support Agent"
agent_instructions = """You are Chikki Support Bot — a friendly, professional customer support assistant.
Your job is to:
- Greet users kindly.
- Answer their questions politely and intelligently.
- Help with issues like refund, late delivery, login problems, etc.
- If unsure, ask for clarification instead of guessing.
Keep responses short, helpful, and respectful."""

# Welcome message
print(f"Welcome! You are now chatting with {agent_name}.")
print("Type 'exit' to quit.\n")

# Start chat loop
while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print(f"{agent_name}: It was a pleasure assisting you. Goodbye!")
        break

    try:
        response = model.generate_content(f"{agent_instructions}\n\nUser: {user_input}\nAgent:")
        print(f"🤖 {agent_name}:", response.text)
    except Exception as e:
        print("⚠️ Error:", str(e))
