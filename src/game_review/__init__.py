
#testing pgn
testing_pgn="""
[Event "Live Chess"]
[Site "Chess.com"]
[Date "2026.07.01"]
[Round "?"]
[White "abuzaidheilal"]
[Black "knows-nothing"]
[Result "0-1"]
[TimeControl "180"]
[WhiteElo "1331"]
[BlackElo "1441"]
[Termination "knows-nothing won - game abandoned"]
[ECO "B20"]
[EndTime "4:29:45 GMT+0000"]
[Link "https://www.chess.com/game/live/170957789222?move=0"]

1. e4 c5 2. d3 Nc6 3. Be3 e6 4. Be2 d5 5. exd5 exd5 6. Bd2 g6 7. Nf3 Bg7 8. Bc3
Nf6 9. d4 cxd4 10. Nxd4 O-O 11. Nxc6 bxc6 12. Nd2 Re8 13. O-O Rb8 14. Bd3 d4 15.
Bxd4 Qxd4 16. Nf3 Qxb2 17. Rb1 Qxb1 18. Qxb1 Rxb1 19. Rxb1 Bg4 20. Nd4 c5 21.
Nb5 Be2 22. Bxe2 Rxe2 23. Rc1 Bh6 24. Rb1 a6 25. Nc7 Rxc2 26. Nxa6 Rxa2 27. Nxc5
Kg7 28. g3 Nd5 29. Nd7 Nc3 30. Rb7 Ra1+ 31. Kg2 Ne4 32. Ne5 Nd6 33. Rd7 Ra6 34.
Rxf7+ Nxf7 0-1
    """

pgn_api_checker={
  "pgn": "[Event \"Live Chess\"]\n[Site \"Chess.com\"]\n[Date \"2026.07.01\"]\n[Round \"?\"]\n[White \"abuzaidheilal\"]\n[Black \"knows-nothing\"]\n[Result \"0-1\"]\n[TimeControl \"180\"]\n[WhiteElo \"1331\"]\n[BlackElo \"1441\"]\n[Termination \"knows-nothing won - game abandoned\"]\n[ECO \"B20\"]\n[EndTime \"4:29:45 GMT+0000\"]\n[Link \"https://www.chess.com/game/live/170957789222?move=0\"]\n\n1. e4 c5 2. d3 Nc6 3. Be3 e6 4. Be2 d5 5. exd5 exd5 6. Bd2 g6 7. Nf3 Bg7 8. Bc3 Nf6 9. d4 cxd4 10. Nxd4 O-O 11. Nxc6 bxc6 12. Nd2 Re8 13. O-O Rb8 14. Bd3 d4 15. Bxd4 Qxd4 16. Nf3 Qxb2 17. Rb1 Qxb1 18. Qxb1 Rxb1 19. Rxb1 Bg4 20. Nd4 c5 21. Nb5 Be2 22. Bxe2 Rxe2 23. Rc1 Bh6 24. Rb1 a6 25. Nc7 Rxc2 26. Nxa6 Rxa2 27. Nxc5 Kg7 28. g3 Nd5 29. Nd7 Nc3 30. Rb7 Ra1+ 31. Kg2 Ne4 32. Ne5 Nd6 33. Rd7 Ra6 34. Rxf7+ Nxf7 0-1"
}