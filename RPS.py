import random

def player(prev_play):
    
    if not hasattr(player, "opponent_history"):
        player.opponent_history = []
        player.my_history = []

    if prev_play != "":
        player.opponent_history.append(prev_play)

    counter = {"R": "P", "P": "S", "S": "R"}

    # First move
    if len(player.my_history) == 0:
        move = random.choice(["R", "P", "S"])
        player.my_history.append(move)
        return move

    # Beat Kris (uses your history)
    my_last = player.my_history[-1]
    anti_kris = counter[my_last]

    # Pattern detection (Quincy)
    if len(player.opponent_history) >= 6:
        pattern = player.opponent_history[-3:]
        for i in range(len(player.opponent_history) - 3):
            if player.opponent_history[i:i+3] == pattern:
                if i + 3 < len(player.opponent_history):
                    move = counter[player.opponent_history[i+3]]
                    player.my_history.append(move)
                    return move

    # Frequency (Mrugesh)
    freq = {"R":0,"P":0,"S":0}
    for m in player.opponent_history:
        freq[m] += 1

    most_common = max(freq, key=freq.get)
    anti_mrugesh = counter[most_common]

    # Mix strategy
    if random.random() < 0.6:
        move = anti_kris
    else:
        move = anti_mrugesh

    player.my_history.append(move)
    return move
