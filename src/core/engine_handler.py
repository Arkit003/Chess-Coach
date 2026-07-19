import chess
import chess.engine


#Todo : add a stockfish bar on the frontend board
#Todo :Handle the issues commited to github
    
    

class EngineHandler:
    def __init__(self):
        self.engine=chess.engine.SimpleEngine.popen_uci(
    "/home/ark/coding/chess_coach/src/stockfish/stockfish/stockfish-ubuntu-x86-64-avx2"
)

    def get_evaluations(self,fen:str):
        '''
        Takes the fen of the Postion and gives out the Top 3 moves

        returns example: [{'uci': 'h5f6', 'san': 'Nxf6+', 'score': 719}, 
        {'uci': 'b2e5', 'san': 'Bxe5', 'score': 414}, 
        {'uci': 'a1h1', 'san': 'Rah1', 'score': 316}]
        '''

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
        # self.engine.quit()        
        return self._converting_to_san(board,evaluations)

    def close(self):
        if self.engine:
            self.engine.quit()
    
    def _converting_to_san(self, board, top_moves):
        """
        Converting uci to san
        """
        converted = []

        for move in top_moves:
            chess_move = chess.Move.from_uci(move["move"])

            converted.append({
                "uci": move["move"],
                "san": board.san(chess_move),
                "score": move["score"],
            })

        return converted        
    

if __name__=="__main__":
    engine_handler=EngineHandler()
    res=engine_handler.get_evaluations("r4nk1/1r5q/1p1p1p1b/2p1pPpN/PpP1P1Q1/8/1B1P1KPR/R7 w - - 12 31")
    print(res)
    engine_handler.engine.quit()