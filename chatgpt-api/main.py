import requests
import os

API_KEY = os.getenv("OPENAI_API_KEY")#get environment variable «получить переменную окружения»
API_URL = "https://api.openai.com/v1/chat/completions"

def ask_chatgpt(user_input): 
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}"
    }

    data = {
        "model": "gpt-4o-mini",
        "messages": [{"role": "user", "content": user_input}]  
    }

    response = requests.post(API_URL, headers=headers, json=data)
    return response.json()["choices"][0]["message"]["content"]


def ask_chatgpt(prompt):
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}"
    }
    data = {
        "model": "gpt-4o-mini",
        "messages": [{"role": "user", "content": prompt}]
    }
    response = requests.post(API_URL, headers=headers, json=data)
    return response.json()["choices"][0]["message"]["content"]

if __name__ == "__main__":
    user_input = input("Введите предложение: ")
    answer = ask_chatgpt(user_input)
    print("\nОтвет от API:\n", answer)