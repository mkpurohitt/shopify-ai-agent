import requests
import os

# Secrets should be loaded from Environment Variables
SHOP = os.getenv("SHOPIFY_SHOP_DOMAIN", "test-store.myshopify.com")
TOKEN = os.getenv("SHOPIFY_ACCESS_TOKEN", "shpat_xxxxxxxx")
SECRET = os.getenv("SHOPIFY_API_SECRET", "xxxxxxxx")

URL = f"https://{SHOP}/admin/api/2024-01/shop.json"

def test_token_auth():
    print("Testing X-Shopify-Access-Token...")
    headers = {"X-Shopify-Access-Token": TOKEN}
    r = requests.get(URL, headers=headers)
    print(f"Status: {r.status_code}, Body: {r.text[:100]}")

if __name__ == "__main__":
    if TOKEN == "shpat_xxxxxxxx":
        print("Please set SHOPIFY_ACCESS_TOKEN env var to test.")
    else:
        test_token_auth()
