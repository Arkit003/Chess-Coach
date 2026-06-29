import chess
import chess.engine




    
    
# print(result.move)
class EnigineHandler:
    def __init__(self):
        self.engine=chess.engine.SimpleEngine.popen_uci(
    "/home/ark/coding/chess_coach/src/stockfish/stockfish/stockfish-ubuntu-x86-64-avx2"
)

    def get_evaluations(self,fen:str):
        board=chess.Board(fen)
        info=self.engine.analyse(board,chess.engine.Limit(time=0.1),multipv=3)
        # return info['score'],info['pv'][0]
        evaluations=[]
        
        for i in range(3):
            top_moves={}
            moves_info=info[i]
            top_moves['move']=moves_info['pv'][0].uci()
            top_moves['score']=moves_info['score'].white().score(mate_score=10000)
            evaluations.append(top_moves)

        return evaluations
    
if __name__=="__main__":
    engine_handler=EnigineHandler()
    res=engine_handler.get_evaluations("r4nk1/1r5q/1p1p1p1b/2p1pPpN/PpP1P1Q1/8/1B1P1KPR/R7 w - - 12 31")
    print(res)
    engine_handler.engine.quit()