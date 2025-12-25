from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
from dotenv import load_dotenv
from agent import ShopAgent

load_dotenv()

app = FastAPI()

class QueryRequest(BaseModel):
    shop_domain: str
    access_token: str
    query: str

@app.get("/")
def read_root():
    return {"status": "AI Service Running"}

@app.post("/ask")
async def ask_agent(request: QueryRequest):
    try:
        agent = ShopAgent(request.shop_domain, request.access_token)
        response = agent.process_query(request.query)
        return {"answer": response}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
