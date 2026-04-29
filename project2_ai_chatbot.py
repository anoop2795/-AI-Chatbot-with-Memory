# ============================================
# Project 2: AI Chatbot with Memory
# Built with: Python, Groq API
# Author: Anoop Kumar
# ============================================

# Step 1: Install required libraries
# Run this in terminal or Colab: pip install groq

from groq import Groq
from google.colab import userdata

# Setup Groq client
client = Groq(api_key=userdata.get('GROQ_KEY'))

# This list is the "memory" — stores the whole conversation
conversation_history = []

def chat(user_message):
    """Send message to AI and get response with memory"""
    # Add user message to memory
    conversation_history.append({
        "role": "user",
        "content": user_message
    })

    # Send full conversation to AI
    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": "You are a helpful friendly assistant."}
        ] + conversation_history
    )

    # Get AI reply
    ai_reply = response.choices[0].message.content

    # Add AI reply to memory too
    conversation_history.append({
        "role": "assistant",
        "content": ai_reply
    })

    return ai_reply

# Start chatting!
print("AI Chatbot started! Type 'bye' to exit.\n")
while True:
    user_input = input("You: ")
    if user_input.lower() in ["exit", "quit", "bye"]:
        print("AI: Goodbye! 👋")
        break
    reply = chat(user_input)
    print(f"AI: {reply}\n")
