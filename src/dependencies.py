from src.core.engine_handler import EngineHandler
from src.core.heuristic_agent import ChessAgents
from src.game_review.review_service import ReviewService
from src.llm.commentry import ChessLLM
from src.llm.prompts import userprompt,commentryprompt


engine_handler=EngineHandler()
chess_agents=ChessAgents()
chess_llm=ChessLLM(userprompt,commentryprompt)

# if we create ReviewService like this it will asks pgn for every indivisual move ,
#so we are creating a global object for it 
class ReviewState:
    def __init__(self):
        self.review_service=None
state=ReviewState()