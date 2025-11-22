import os
import openai
import requests
from transformers import pipeline

openai.api_key = os.getenv("OPENAI_API_KEY")

def chat_openai(prompt, history=None):
    messages = [{"role": "system", "content": "You are a helpful, friendly AI assistant."}]
    if history:
        messages += history
    messages.append({"role": "user", "content": prompt})
    response = openai.ChatCompletion.create(
        model="gpt-3.5-turbo",
        messages=messages,
        max_tokens=200
    )
    return response.choices[0].message['content']

def chat_huggingface(prompt):
    api_key = os.getenv("HUGGINGFACE_API_KEY")
    url = "https://api-inference.huggingface.co/models/microsoft/DialoGPT-medium"
    headers = {"Authorization": f"Bearer {api_key}"}
    payload = {"inputs": {"text": prompt}}
    response = requests.post(url, headers=headers, json=payload)
    return response.json()[0]['generated_text']

local_chatbot = pipeline("text-generation", model="microsoft/DialoGPT-medium")
def chat_local(prompt):
    # Generate a response with max_new_tokens=100 for a short reply
    result = local_chatbot(prompt, max_new_tokens=100)
    return result[0]['generated_text']