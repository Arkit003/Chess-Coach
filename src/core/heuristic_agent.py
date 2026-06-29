import chess
from src.core.engine_handler import EngineHandler

class ChessAgents:
    def __init__(self):
        self.threshold_null_move=200
        
    def null_move(self, fen:str, engine_handler:EngineHandler):
        """ it give the same color two chances by skipping a move 
            and if the evaluation change from +0.0 to +9.0 we would know the queen is hanging

            if doesn't work if the king is in check tho.

            return: {'threat_detected': True, 'threatning_move': 'h7f7', 'changed_cp': 597}
            or {"threat_detected":False,"changed_cp":changed_eval}(if the condition doesn't meet)
            or {"threat_detected":False,"reason":"King in check"} (if king in check)

        """
        board=chess.Board(fen)
        prev_evaluation=engine_handler.get_evaluations(fen)
        if board.is_check()==False:
            board.push(chess.Move.null())
        else:
            return {"threat_detected":False,"reason":"King in check"}
        curr_evaluations=engine_handler.get_evaluations(board.fen())
        changed_eval=prev_evaluation[0]['score'] -curr_evaluations[0]['score']

        threat_detected=False
        if abs(changed_eval)>=self.threshold_null_move:
            threat_detected=True
        if threat_detected==True:
            evaluations={"threat_detected":threat_detected,
                     "threatning_move":curr_evaluations[0]['move'],
                     "changed_cp":changed_eval}
        else:
            evaluations={"threat_detected":False,"changed_cp":changed_eval}

        # board.pop()#getting back the initial position(but not needed now )
        return evaluations
    
if __name__=="__main__":
    engine_handler=EngineHandler()
    chess_agent=ChessAgents()
    
    eval=chess_agent.null_move("r4nk1/1r5q/1p1p1p1b/2p1pPpN/PpP1P1Q1/8/1B1P1KPR/R7 w - - 12 31",engine_handler)
    print(eval)