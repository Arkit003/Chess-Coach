from fastapi import APIRouter
from fastapi.exceptions import HTTPException
from src.schema.schema import (
    ReviewServiceOutput,
    ReviewUploadRequest,
    ReviewUploadResponse)
from src.game_review.review_service import ReviewService
from src.dependencies import engine_handler,chess_agents,chess_llm,state

router=APIRouter(prefix="/review",tags=["Review"])

@router.post("/upload",response_model=ReviewUploadResponse)
def upload(request: ReviewUploadRequest):
    state.review_service = ReviewService(
        request.pgn,
        engine_handler,
        chess_agents,
        chess_llm,
    )
    review_service=state.review_service
    game_info=review_service.get_game_info()
    return {"status": "Game loaded",
            "game_info":game_info}

@router.get("/move/{idx}", response_model=ReviewServiceOutput)
async def review(idx:int):
    if state.review_service is None:
        raise HTTPException(
            status_code=400,
            detail="No PGN uploaded."
        )
    
    review_service=state.review_service
    
    try:
        commentary = state.review_service.review_move(idx)
    except IndexError:
        raise HTTPException(
            status_code=404,
            detail="Move index out of range."
        )
    return {
        "commentary":commentary
    }