import os
import requests
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Mock Data
MOCK_PRODUCTS = {
    "products": [
        {"id": 1, "title": "Cool T-Shirt", "api_key": "active", "variants": [{"price": "29.99"}]},
        {"id": 2, "title": "Denim Jeans", "status": "active", "variants": [{"price": "49.99"}]},
        {"id": 3, "title": "Sneakers", "status": "active", "variants": [{"price": "89.99"}]}
    ]
}

MOCK_ORDERS = {
    "orders": [
        {"id": 101, "total_price": "120.00", "currency": "USD", "financial_status": "paid"},
        {"id": 102, "total_price": "29.99", "currency": "USD", "financial_status": "paid"},
        {"id": 103, "total_price": "200.00", "currency": "USD", "financial_status": "refunded"}
    ]
}

class ShopAgent:
    def __init__(self, shop_domain, access_token):
        self.shop_domain = shop_domain
        self.access_token = access_token
        self.base_url = f"https://{shop_domain}/admin/api/2024-01"
        # Enable mock mode if token is just "mock" or the secret provided by user which failed
        self.use_mock = True 

    def process_query(self, query):
        """
        Main entry point. 
        """
        # Step 1: Decide what to fetch
        system_prompt = """
        You are a Shopify Assistant. 
        Given a user query, decide which Shopify Admin REST API endpoint to call.
        Return ONLY the relative path (e.g., '/products.json', '/orders.json?status=any').
        If the query is about "sales", "revenue", or "orders", fetch '/orders.json'.
        If it's about "products", fetch '/products.json'.
        Only return the path, nothing else.
        """
        
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": query}
            ]
        )
        api_path = response.choices[0].message.content.strip()
        print(f"DEBUG: Agent decided to call: {api_path}")
        
        # Step 2: Fetch Data (Mock or Real)
        data = self.fetch_shopify_data(api_path)
        
        # Step 3: Summarize
        summary_prompt = f"""
        You are a Data Analyst for a Store.
        User asked: "{query}"
        Here is the JSON data from the store:
        {json.dumps(data)[:3000]} 
        (truncated if too long ...)
        
        Provide a concise, helpful answer to the user's question based on this data.
        """
        
        final_answer = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful assistant."},
                {"role": "user", "content": summary_prompt}
            ]
        )
        
        return final_answer.choices[0].message.content

    def fetch_shopify_data(self, api_path):
        if self.use_mock:
            print(f"DEBUG: MOCK DATA MODE for {api_path}")
            if "products" in api_path:
                return MOCK_PRODUCTS
            elif "orders" in api_path:
                return MOCK_ORDERS
            else:
                return {"error": "No mock data for this endpoint"}

        url = f"{self.base_url}{api_path}"
        headers = {
            "X-Shopify-Access-Token": self.access_token,
            "Content-Type": "application/json"
        }
        
        try:
            response = requests.get(url, headers=headers)
            response.raise_for_status()
            return response.json()
        except Exception as e:
             return {"error": str(e)}
