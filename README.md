# Shopify AI Analytics Agent

This project implements an AI-powered Analytics Agent for Shopify. It allows store owners to ask natural language questions about their store data (e.g., "What are my recent products?", "Calculate total sales") and get intelligent answers.

## Architecture

The system consists of two main services:

1.  **Rails Backend (`rails-backend/`)**:
    -   Acts as the main Shopify App (Embedded).
    -   Handles OAuth with Shopify.
    -   Serves as a proxy to the AI Service, injecting secure access tokens.
2.  **AI Service (`ai-service/` - Python FastAPI)**:
    -   Receives the user's query and Shopify Access Token.
    -   **Natural Language Processing**: Uses OpenAI (GPT) to classify intent and determine which Shopify Admin API endpoint to call.
    -   **Data Fetching**: Calls the Shopify Admin API (REST) to retrieve raw JSON data.
    -   **Response Generation**: Feeds the data back to OpenAI to generate a human-readable summary.

![Architecture Flow](https://via.placeholder.com/800x400?text=User+->+Rails+->+Python+AI+->+Shopify+API)

## Setup Instructions

### Prerequisites
-   Python 3.9+
-   Ruby 3.2+ & Rails 7+
-   OpenAI API Key
-   Shopify Partner Account

### 1. AI Service (Python) setup
```bash
cd shopify-ai-agent/ai-service
pip install -r requirements.txt
cp .env.example .env  # Add your OPENAI_API_KEY
uvicorn main:app --reload --port 8000
```

### 2. Rails Backend Setup
*(Requires Ruby installed)*
```bash
cd shopify-ai-agent/rails-backend
bundle install
rails db:migrate
# Configure .env with SHOPIFY_API_KEY and SHOPIFY_API_SECRET
rails server
```

## How it Works

1.  **Intent Recognition**: The agent uses a System Prompt to map natural language (e.g., "sales last week") to specific API paths (e.g., `/orders.json`).
2.  **Mock Mode vs Real Mode**:
    -   The current implementation in `agent.py` supports a `MOCK_MODE` for testing without valid OAuth tokens.
    -   To enable Real Mode, ensure valid `X-Shopify-Access-Token` is passed.

## Example Request (Direct to AI Service)
```bash
POST http://localhost:8000/ask
{
  "shop_domain": "test-store.myshopify.com",
  "access_token": "shpat_xxxxxxxx",
  "query": "What are my best selling products?"
}
```

## Deliverables Checklist
- [x] Python AI Service (FastAPI)
- [x] Shopify API Integration Logic (mocked & real paths)
- [x] OpenAI Integration
- [x] Rails App Structure (Controllers/Routes)
