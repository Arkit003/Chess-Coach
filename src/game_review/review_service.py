    # import chess.pgn
    # import io

    # from src.game_review import pgn 

    # class GameReview:

    #     '''
    #     Note: the Stringio wont read the pgn if its intended it has to be in 
    #     specific format

    #     '''
    #     def __init__(self, pgn_string: str):
    #         self.pgn = pgn_string
            
    #         pgn_io = io.StringIO(self.pgn.strip()) #Purposed as in the python-chess docs
    #         self.game = chess.pgn.read_game(pgn_io)
        
    #     def reviews(self):
    #         if self.game is None:
    #             return []

    #         board = self.game.board()
    #         timeline = []

    #         for node in self.game.mainline():
    #             entry = {
    #                 "move_number": board.fullmove_number,
    #                 "side": "white" if board.turn == chess.WHITE else "black",
    #                 "fen_before": board.fen(),
    #                 "san": node.san(),
    #                 "uci": node.move.uci(),
    #             }

    #             board.push(node.move)

    #             entry["fen_after"] = board.fen()

    #             timeline.append(entry)

    #         return timeline

    #     def pgn_info_parser(self):
    #         if self.game is None:
    #             return {}
    #         #the chess-python library already handles the headers we dont need to parse by regex
    #         game_info = {
    #             "white_name": self.game.headers.get("White", "White"),
    #             "white_elo": self.game.headers.get("WhiteElo", "0"),
    #             "black_name": self.game.headers.get("Black", "Black"),
    #             "black_elo": self.game.headers.get("BlackElo", "0"),
    #             "result": self.game.headers.get("Result", "No info")
    #         }
            
    #         return game_info

