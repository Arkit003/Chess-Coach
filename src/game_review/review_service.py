from src.game_review.session import ReviewSession
from src.game_review.parser import Parser
from src.core.engine_handler import EngineHandler
from src.core.heuristic_agent import ChessAgents
from src.llm.commentry import ChessLLM

#testing imports
from src.llm.prompts import userprompt,commentryprompt
from src.game_review import testing_pgn

class ReviewService:
    def __init__(self,pgn,engine_handler:EngineHandler,chess_agents:ChessAgents,chess_llm:ChessLLM):
        self.engine_handler=engine_handler
        self.chess_agents=chess_agents
        self.chess_llm=chess_llm
        self.session=self.create_session(pgn)

    def review_move(self,move_idx):
        '''
        Note- #TODO: not handles a new line from engine for now

        gives our the commentry/analysis over the position with checking if it is actually in the 
        cached analysis or not 
        if not then generates the commentry 
        
        params:
        move_idx
        
        Returns :
        '''
        if self.session.has_analysis(move_idx):
            analysis=self.session.get_cached_analysis(move_idx)
        else:
            analysis=self._generate_analysis(move_idx)
        
        return analysis
    
    def _generate_analysis(self,move_idx):
        before_fen=self.session.get_before_fen(move_idx)
        top_moves=self.engine_handler.get_evaluations(before_fen)
        # after_fen=self.session.get_after_fen(move_idx)
        # after_eval=self.engine_handler.get_evaluations(after_fen)
        move_played=self.session.get_move(move_idx)

        threat_analysis=self.chess_agents.null_move(before_fen,self.engine_handler)

        analysis=self.chess_llm.commentry(before_fen,top_moves,threat_analysis,move_played)

        self.session.cache_analysis(move_idx,analysis)
        return analysis
    
    def get_game_info(self):
        return self.session.headers


    def create_session(self,pgn):
        parser=Parser(pgn)
        timeline=parser.game_info()
        headers=parser.pgn_info_parser()
        session=ReviewSession(timeline,headers)
        return session

   
        

