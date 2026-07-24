#for testing out the engine backend

from fastapi import APIRouter
from src.schema.schema import ChessRequest,Evaluation
from src.dependencies import engine_handler,chess_agents,chess_llm

router=APIRouter(prefix="/analyze",tags=["Analyze"])


@router.post("/",response_model=Evaluation)
async def analyze(request:ChessRequest)->dict:

    top_moves=engine_handler.get_evaluations(request.fen)
    threat_analysis = chess_agents.null_move(request.fen,engine_handler)
    commentary=chess_llm.commentry(request.fen,top_moves,threat_analysis,request.move_played)
    return {
        "top_moves":top_moves,
        "threat_analysis":threat_analysis,
        "commentary":commentary
    }