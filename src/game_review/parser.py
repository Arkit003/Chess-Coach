import io
import chess.pgn
from src.game_review import testing_pgn

class Parser:
    def __init__(self,pgn:str):
        self.pgn=pgn
        parsed_pgn=io.StringIO(self.pgn.strip())
        self.game=chess.pgn.read_game(parsed_pgn)

    def game_info(self):
        if self.game is None:
            return []

        board = self.game.board()
        timeline = []

        for node in self.game.mainline():
            entry = {
                "move_number": board.fullmove_number,
                "move":node.move,
                "side": "white" if board.turn == chess.WHITE else "black",
                "fen_before": board.fen(),
                "san": node.san(),
                "uci": node.move.uci(),
            }

            board.push(node.move)

            entry["fen_after"] = board.fen()

            timeline.append(entry)

        return timeline

    def pgn_info_parser(self):
        """
        Handles the header parsing of the pgn
        
        Returns:
        game_info = {
            "white_name":y,
            "white_elo": 1453,
            "black_name": x,
            "black_elo": 456,
            "result":1-0, 
        }
        """
        if self.game is None:
            return {}
        #the chess-python library already handles the headers we dont need to parse by regex
        game_info = {
            "white_name": self.game.headers.get("White", "White"),
            "white_elo": self.game.headers.get("WhiteElo", "0"),
            "black_name": self.game.headers.get("Black", "Black"),
            "black_elo": self.game.headers.get("BlackElo", "0"),
            "result": self.game.headers.get("Result", "No info")
        }
        
        return game_info


if __name__ == "__main__":
    
    game_review = Parser(pgn)

    print(" Game Info")
    print(game_review.pgn_info_parser())
    
    print("\nGame Moves")
    moves = game_review.reviews()
    if moves:
        print(moves[0],moves[1])

