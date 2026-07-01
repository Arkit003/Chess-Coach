from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List,Optional

from src.core.engine_handler import EngineHandler
from src.core.heuristic_agent import ChessAgents
from src.llm.commentry import ChessLLM
from src.llm.prompts import userprompt,commentryprompt
from src.game_review.review import GameReview


app=FastAPI(
    title="Chess Coach",
    version="1.0.0"
)
engine_handler=EngineHandler()
chess_agents=ChessAgents()
chess_llm=ChessLLM(userprompt,commentryprompt)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"], #Todo:change this before conecting to the frontend.
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChessRequest(BaseModel):
    fen:str
    move_played:str="Unknown"

class Evaluation(BaseModel):
    top_moves:List[dict]
    threat_analysis:dict
    commentary:str


class ReviewRequest(BaseModel):
    pgn: str


class GameInfo(BaseModel):
    white_name: str
    white_elo: str
    black_name: str
    black_elo: str
    result: str


class ReviewMove(BaseModel):
    move_number: int
    side: str

    san: str
    uci: str

    fen_before: str
    fen_after: str


class ReviewSession(BaseModel):
    game_info: GameInfo
    moves: List[ReviewMove]



@app.post("/analyze",response_model=Evaluation)
async def analyze(request:ChessRequest)->dict:

    top_moves=engine_handler.get_evaluations(request.fen)
    threat_analysis = chess_agents.null_move(request.fen,engine_handler)
    commentary=chess_llm.commentry(request.fen,top_moves,threat_analysis,request.move_played)
    return {
        "top_moves":top_moves,
        "threat_analysis":threat_analysis,
        "commentary":commentary
    }

@app.post("/review", response_model=ReviewSession)
async def review(request: ReviewRequest):

    review = GameReview(request.pgn)

    return ReviewSession(
        game_info=GameInfo(**review.pgn_info_parser()),
        moves=[
            ReviewMove(**move)
            for move in review.reviews()
        ]
    )