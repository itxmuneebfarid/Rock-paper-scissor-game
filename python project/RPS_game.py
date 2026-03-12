
# RPS_game.py
import random

# Define the bots
def quincy(prev_play, history=[]):
    """Always plays Rock"""
    return "R"

def r2d2(prev_play, history=[]):
    """Cycles R -> P -> S"""
    sequence = ["R", "P", "S"]
    if not history:
        history.append("R")
        return "R"
    next_move = sequence[(sequence.index(history[-1]) + 1) % 3]
    history.append(next_move)
    return next_move

def terminator(prev_play, history=[]):
    """Repeats opponent's last move"""
    if prev_play:
        history.append(prev_play)
        return prev_play
    return random.choice(["R", "P", "S"])

def hal9000(prev_play, history=[]):
    """Chooses the move that would have beaten your last move"""
    if prev_play:
        history.append(prev_play)
        if prev_play == "R":
            return "P"
        elif prev_play == "P":
            return "S"
        else:
            return "R"
    return random.choice(["R", "P", "S"])

# Play function
def play(player1, player2, num_games=100, verbose=False):
    p1_score, p2_score = 0, 0
    p1_history, p2_history = [], []

    for i in range(num_games):
        p1_move = player1(p2_history[-1] if p2_history else "")
        p2_move = player2(p1_history[-1] if p1_history else "")

        p1_history.append(p1_move)
        p2_history.append(p2_move)

        # Determine winner
        if p1_move == p2_move:
            winner = None
        elif (p1_move, p2_move) in [("R", "S"), ("P", "R"), ("S", "P")]:
            winner = "player1"
            p1_score += 1
        else:
            winner = "player2"
            p2_score += 1

        if verbose:
            print(f"Game {i+1}: Player1({p1_move}) vs Player2({p2_move}) => {winner}")

    print(f"Final Score: Player1 {p1_score} - Player2 {p2_score}")
    return p1_score, p2_score