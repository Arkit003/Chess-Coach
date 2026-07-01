import re
import chess.pgn
import io
#testing pgn

from src.game_review import pgn 

class GameReview:
    def __init__(self, pgn_string: str):
        self.pgn = pgn_string
        
        pgn_io = io.StringIO(self.pgn.strip())
        self.game = chess.pgn.read_game(pgn_io)
    
    def reviews(self):

        if self.game is None:
            return []

        board = self.game.board()
        game_data = []
        current_turn_dict = None
        
        for node in self.game.mainline():
            move_number = board.fullmove_number
            is_white = board.turn == chess.WHITE

            san_move = node.san()
            board.push(node.move)
            current_fen = board.fen()

            if is_white:
                current_turn_dict = {
                    "turn": move_number,
                    "white": san_move,
                    "white_fen": current_fen,
                    "black": None,
                    "black_fen": None
                }
                game_data.append(current_turn_dict)
            else:
                if current_turn_dict:
                    current_turn_dict['black'] = san_move
                    current_turn_dict['black_fen'] = current_fen
                    
        return game_data

    def pgn_info_parser(self):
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
    
    game_review = GameReview(pgn_string=pgn)

    # Test the header extraction
    print("--- Game Info ---")
    print(game_review.pgn_info_parser())
    
    # Test the move extraction
    print("\n--- Game Moves ---")
    moves = game_review.reviews()
    if moves:
        print(moves)