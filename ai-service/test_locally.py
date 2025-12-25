import requests
import json
import os

# Configuration
API_URL = "http://127.0.0.1:8000/ask"
SHOP_DOMAIN = "testingassignment.myshopify.com"
ACCESS_TOKEN = "mock_token" 

# Test Questions
questions = [
    "What are my recent products?",
    "What is my total sales revenue from recent orders?" 
]

def test_question(q):
    print(f"--- Asking: {q} ---")
    payload = {
        "shop_domain": SHOP_DOMAIN,
        "access_token": ACCESS_TOKEN,
        "query": q
    }
    
    try:
        response = requests.post(API_URL, json=payload)
        response.raise_for_status()
        print("Answer:", response.json().get("answer"))
        print("-" * 20)
    except Exception as e:
        print("Error:", e)

if __name__ == "__main__":
    for q in questions:
        test_question(q)
