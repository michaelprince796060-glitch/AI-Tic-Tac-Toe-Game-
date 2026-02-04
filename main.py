from game_brain import Brain
game=Brain()
print("POSITIONS ARE LABELLED 1 to 9")
print('''  |   |  
---------
  |   |  
---------
  |   |  \n''')

Board=['''1 | 2 | 3
---------
4 | 5 | 6
---------
7 | 8 | 9
''']

# TO CHECK IF PLAYER SELECTS RIGHT CHOICE AND ASSIGN VALUES TO EACH PLAYER
while True:
    player_1 = input("select between X and O : \n").upper()
    if player_1 not in ("X","O"):
        print("Invalid choice")
    else:
        player_2 ="O" if player_1 == "X" else "X"
        print(f"player is {player_1}")
        print(f"BOT is {player_2}")
        break


# EMPTY BOARD TO MONITOR THE POSITIONS OCCUPIED/PLAYED
board=['' ,'', '','','','','','','']


# PICKING POSITIONS AND CHECKING FOR WIN
while True:
    game.player_play(board=board,player=player_1,t_player="player")
    # print(board)
    if not game.check(board, player_1,t_player="player1"):
        break


    game.bot_brain(board=board,player=player_1,bot=player_2,t_player="BOT")
    # print(board)
    if not game.check(board, player_2,t_player="BOT"):
        break


