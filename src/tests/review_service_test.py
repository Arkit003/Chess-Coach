from src.game_review.session import ReviewSession
from src.game_review.parser import Parser
from src.core.engine_handler import EngineHandler
from src.core.heuristic_agent import ChessAgents
from src.llm.commentry import ChessLLM
from src.game_review.review_service import ReviewService

#testing imports
from src.llm.prompts import userprompt,commentryprompt
from src.game_review import testing_pgn

engine_handler=EngineHandler()
chess_agent=ChessAgents()
chess_llm=ChessLLM(userprompt,commentryprompt)
review=ReviewService(testing_pgn,engine_handler,chess_agent,chess_llm)
ana=review.review_move(16)
print(ana)