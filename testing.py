# winning_positions = [{board[0], board[1], board[2]}, (board[3], board[4], board[5]),
#                      (board[6], board[7], board[8]), (board[0], board[3], board[6]),
#                      (board[1], board[4], board[7]), (board[2], board[5], board[8]),
#                      (board[0], board[4], board[8]), (board[2], board[4], board[6])]
import random
board=['','', '','','','','','','']
winning_chances = [{"1": board[1], "3": board[3], "5": board[5], "7": board[7]},
                   {"4": board[4]},
                   {"0": board[0], "2": board[2], "6": board[6], "8": board[8]},
                   ]

win_chance= random.choice(winning_chances)
print(f" initial win selection {win_chance}")
win_chance_value=list(win_chance.values())
win_chance_keys=list(win_chance.keys())
# print(len(win_chance_value))

while True:
    if all(board[int(pos)] !="" for pos in win_chance_keys):
        win_chance = random.choice(winning_chances)
        win_chance_value = list(win_chance.values())
        win_chance_keys = list(win_chance.keys())
        print(f"better chance {win_chance}")
    else:
        break
played=0
for value in win_chance_value:
    if played <1:
        if value == "":
            pos=win_chance_value.index("")
            bot_pos=int(win_chance_keys[pos])
            print(bot_pos)
            board[bot_pos]="O"
            print(f"Board {board}")
            played +=1





# print(win_chance_value)
# print(win_chance_keys)
played=0
# for win_pos in win_chance_value:
#     if played <1 :
#         if




# winning_positions = [{"0": board[0], "1": board[1], "2": board[2]},
#                      {"3": board[3], "4": board[4], "5": board[5]},
#                      {"6": board[6], "7": board[7], "8": board[8]},
#                      {"0": board[0], "3": board[3], "6": board[6]},
#                      {"1": board[1], "4": board[4], "7": board[7]},
#                      {"2": board[2], "5": board[5], "8": board[8]},
#                      {"0": board[0], "4": board[4], "8": board[8]},
#                      {"2": board[2], "4": board[4], "6": board[6]},
#                      ]
# bot_dict=random.choice(winning_positions)

# win_position=""
#
# if not win_position:
#     print("empty")
# else:
#     print("filled")

# print(win_position)
# d=random.choice(winning_positions)
# print(d)
# data=list(d.values())
# if data.count("X") == 2 and data.count("") == 1:
#     pos=data.index("")
#     print(pos)
#     data_key_list=list(d.keys())
#     print(data_key_list[pos])

# variable =0
# variable+=1
# print(variable)



# data=list(data.keys())
#
# d=random.choice(data)
# print(d)

# chances = {"1": board[1], "3": board[3], "5": board[5], "7": board[7]}
# keys = list(chances.keys())
# print(keys)
# values = list(chances.values())
# print(values)
# random_value = random.choice(values)
# print(random_value)
# pos = values.index(random_value)
# print(pos)
# print(keys[pos])

# while True:
#     if random_value == "":
#         pos = values.index(random_value)
#         print(pos)
#         key=keys[pos]
#         print(key)
#         break
#
#     else:
#         random_value=random.choice(values)

