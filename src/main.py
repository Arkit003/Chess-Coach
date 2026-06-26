from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List,Optional



app=FastAPI(
    title="Chess Coach",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], #Todo:change this for conecting to the frontend.
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

#would be fed into the stockfish 
class AnalyzeMoveRequest(BaseModel):
    fen:str
    move_history:Optional[List[str]]=[]

class Commentry(BaseModel):
    evaluation:str
    tactics_found:List[str]
    commentry:str

@app.get('/')
async def root():
    return {"message":"chess coach is running"}

@app.post("analyze",response_model=Commentry)
async def analyze(request:AnalyzeMoveRequest):
    return {
        "evaluation":"+1.5",
        "tactics_found":["forks"],
        "commentry":"hiii"

    }
