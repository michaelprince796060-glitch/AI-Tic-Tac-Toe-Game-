import random
import time
class Brain:

    def __init__(self):
        pass

    def player_play(self,board, player, t_player):
        while True:
            player_input = int(input(f"{t_player} enter position to play : "))
            if board[player_input - 1] != "":
                print("position already occupied")
            else:
                board[player_input - 1] = player
                break

        print(f"""
        {board[0]} | {board[1]} | {board[2]}
        ---------
        {board[3]}  | {board[4]} | {board[5]}
        ---------
        {board[6]}  | {board[7]} | {board[8]}
        """)

    def bot_brain(self,board,player,bot,t_player):
        # noinspection PyGlobalUndefined
        global bot_key
        winning_positions = [{"0":board[0], "1":board[1], "2":board[2]},
                             {"3":board[3], "4":board[4], "5":board[5]},
                             {"6":board[6], "7":board[7], "8":board[8]},
                             {"0":board[0], "3":board[3], "6":board[6]},
                             {"1":board[1], "4":board[4], "7":board[7]},
                             {"2":board[2], "5":board[5], "8":board[8]},
                             {"0":board[0], "4":board[4], "8":board[8]},
                             {"2":board[2], "4":board[4], "6":board[6]},
                            ]
        winning_chances = [{"1":board[1], "3":board[3], "5":board[5],"7":board[7]},
                             {"4":board[4]},
                             {"0":board[0], "2":board[2], "6":board[6],"8":board[8]},
                          ]


        # bot_dict=random.choice(winning_positions)
        # bot_list=list(bot_dict.values())
        # print(bot_dict)
        not_played=True
        num_blocked=0





        # TO MAKE THE BOT AWARE OF WINNING CHANCES AND MAKE PLAY
        if not_played:
            for win_pos in winning_positions:
                data = list(win_pos.values())
                # control the number of times to play in a single move
                if num_blocked < 1:
                    if data.count(bot) == 2 and data.count("") == 1:
                        index = data.index("")
                        data_key_list = list(win_pos.keys())
                        board[int(data_key_list[index])] = bot
                        not_played = False
                        num_blocked += 1


        # TO BLOCK PLAYER FROM WINNING
        if not_played:
            for win_pos in winning_positions:
                data=list(win_pos.values())
                # control the number of times to block in a single move
                if num_blocked<1:
                    if data.count(player) == 2 and data.count("") == 1:
                        index= data.index("")
                        data_key_list = list(win_pos.keys())
                        board[int(data_key_list[index])]= bot
                        not_played=False
                        num_blocked +=1

        bot_dict = random.choice(winning_positions)
        bot_list = list(bot_dict.values())

        if not_played:
            # RANDOMLY SELECT WINNING CHANCES POSITION TO PLAY
            win_chance = random.choice(winning_chances)
            win_chance_value = list(win_chance.values())
            win_chance_keys = list(win_chance.keys())

            while True:
                if all(board[int(pos)] for pos in win_chance_keys):
                    win_chance = random.choice(winning_chances)
                    win_chance_value = list(win_chance.values())
                    win_chance_keys = list(win_chance.keys())
                else:
                    break
            played = 0
            for value in win_chance_value:
                if played < 1:
                    if value == "":
                        pos = win_chance_value.index("")
                        bot_pos = int(win_chance_keys[pos])
                        board[bot_pos] =bot
                        played += 1


        time.sleep(1)
        print("--- waiting for bot to play ---")
        time.sleep(3)

        print(f"""
        {board[0]} | {board[1]} | {board[2]}
        ---------
        {board[3]}  | {board[4]} | {board[5]}
        ---------
        {board[6]}  | {board[7]} | {board[8]}
        """)





    def check(self,board,player,t_player):
        winning_positions=[(board[0],board[1],board[2]), (board[3],board[4],board[5]), (board[6],board[7],board[8]), (board[0],board[3],board[6]), (board[1],board[4],board[7]), (board[2],board[5],board[8]), (board[0],board[4],board[8]), (board[2],board[4],board[6])]
        if "" not in board :
            print("It's a Tie!")
            return False
        else:
            for group in winning_positions:
                if player == group[0] and player == group[1] and player == group[2]:
                    print(f"{t_player} wins")
                    return False
                else:
                    pass
            return True



