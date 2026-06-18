from fastapi import FastAPI,Header,HTTPException,Depends
from dotenv import load_dotenv
from app.routes.test import router as test_router
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import ollama
import os

app = FastAPI()
app.include_router(test_router)
load_dotenv()

class addNumberPayload(BaseModel):
    a: int
    b: int
class ChatPayload(BaseModel):

    prompt: str

API_KEY_STORE={os.getenv("test_api_key"):7}

def check_token(x_api_key:str=Header(None)):
    credits=API_KEY_STORE.get(x_api_key,0)
    if credits<=0:
        raise HTTPException(status_code=401,detail="Invalid API Key or no credits")
    return x_api_key

@app.post("/generate")
def respond(payload: ChatPayload, x_api_key: str = Depends(check_token)):
    API_KEY_STORE[x_api_key] -= 1

    response = ollama.chat(
        model="llama3.2:1b",
        messages=[
            {"role": "user", "content": payload.prompt}
        ]
    )

    return {"response": response["message"]["content"]}

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

"""@app.post("/generate")
def respond(payload: ChatPayload):

    return {"response": f"you said: {payload.prompt}"}"""

@app.post("/add")
def result(payload: addNumberPayload):
    return {"result":payload.a+payload.b}