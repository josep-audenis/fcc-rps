import random

# The example function below keeps track of the opponent's history and plays whatever the opponent played two plays ago. It is not a very good player so you will need to change the code to pass the challenge.
def player(prev_play, opponent_history=[]):
    if not prev_play:
        prev_play = 'R'

    opponent_history.append(prev_play)
    prediction = 'P'

    if len(opponent_history) >= 5:
        pattern = "".join(opponent_history[-4:])
        counts = {'R': 0, 'P': 0, 'S': 0}

        for i in range(len(opponent_history) - 5):
            window = "".join(opponent_history[i:i+4])
            next_move = opponent_history[i+4]
            if window == pattern:
                counts[next_move] += 1

        if sum(counts.values()) > 0:
            prediction = max(counts, key=counts.get)

    ideal_response = {'P': 'S', 'R': 'P', 'S': 'R'}

    return ideal_response[prediction]