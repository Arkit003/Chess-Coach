from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List,Optional

from src.core.engine_handler import EngineHandler
from src.core.heuristic_agent import ChessAgents

app=FastAPI(
    title="Chess Coach",
    version="1.0.0"
)
engine_handler=EngineHandler()
chess_agents=ChessAgents()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], #Todo:change this for conecting to the frontend.
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChessRequest(BaseModel):
    fen:str

class Evaluation(BaseModel):
    top_moves:List[dict]
    threat_analysis:dict


@app.post("/analyze",response_model=Evaluation)
async def analyze(request:ChessRequest):
    top_moves=engine_handler.get_evaluations(request.fen)
    threat_analysis = chess_agents.null_move(request.fen,engine_handler)
    return {
        "top_moves":top_moves,
        "threat_analysis":threat_analysis

    }
