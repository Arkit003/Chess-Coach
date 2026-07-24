from pydantic import BaseModel
from typing import List,Optional



class ChessRequest(BaseModel):
    fen:str
    move_played:str="Unknown"

class Evaluation(BaseModel):
    top_moves:List[dict]
    threat_analysis:dict
    commentary:str


class ReviewRequest(BaseModel):
    pgn: str
    move_idx:int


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

# SCHEMAS FOR OUR REVIEW ENDPOINT 
class ReviewServiceOutput(BaseModel):
    commentary:str

class ReviewUploadRequest(BaseModel):
    pgn:str

class ReviewUploadResponse(BaseModel):
    status:str
    game_info:GameInfo