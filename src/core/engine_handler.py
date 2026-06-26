import chess
import chess.engine

engine = chess.engine.SimpleEngine.popen_uci(
    "/home/ark/coding/chess_coach/src/stockfish/stockfish/stockfish-ubuntu-x86-64-avx2"
)

# board=chess.Board(fen="r4nk1/1r5q/1p1p1p1b/2p1pPpN/PpP1P1Q1/8/1B1P1KPR/R7 w - - 12 31")
# result=engine.play(board,limit=chess.engine.Limit(time=0.1))
# info =engine.analyse(board,chess.engine.Limit(time=0.1))
# print(info["score"],(info['pv'])[0])
# engine.quit()

    
    
# print(result.move)
class EnigineHandler:
    def __init__(self):
        pass

    def get_evaluations(self,fen:str):
        board=chess.Board()
        info=engine.analyse(board,chess.engine.Limit(time=0.1))
        return info['score'],info['pv'][0]
    
if __name__=="__main__":
    engine_handler=EnigineHandler()
    res=engine_handler.get_evaluations("r4nk1/1r5q/1p1p1p1b/2p1pPpN/PpP1P1Q1/8/1B1P1KPR/R7 w - - 12 31")
    print(res)
    engine.quit()