# RPS.py

import random
from collections import Counter

# All possible moves
moves = ["R", "P", "S"]

# Function to return the move that beats a given move
def counter_move(move):
    if move == "R":
        return "P"  # Paper beats Rock
    elif move == "P":
        return "S"  # Scissors beats Paper
    elif move == "S":
        return "R"  # Rock beats Scissors
    return random.choice(moves)

# Player function
def player(prev_play, opponent_history=[]):
    """
    Returns the next move based on the opponent's previous moves.
    Uses multiple strategies:
      1. Most common move prediction
      2. Pattern detection for repeating sequences
      3. Randomization to avoid predictability
    """

    # Track opponent history
    if prev_play:
        opponent_history.append(prev_play)

    # First move: choose randomly
    if not opponent_history:
        return random.choice(moves)

    # --- Strategy 1: Beat the most common move ---
    most_common_move = Counter(opponent_history).most_common(1)[0][0]
    predicted_move = counter_move(most_common_move)

    # --- Strategy 2: Detect simple repeating patterns ---
    # Look at last 2 moves
    if len(opponent_history) >= 2:
        last_two = opponent_history[-2:]
        # If opponent repeats pattern, play counter to predicted next move
        pattern_counts = {}
        for i in range(len(opponent_history)-2):
            pattern = tuple(opponent_history[i:i+2])
            next_move = opponent_history[i+2]
            if pattern not in pattern_counts:
                pattern_counts[pattern] = Counter()
            pattern_counts[pattern][next_move] += 1
        last_pattern = tuple(last_two)
        if last_pattern in pattern_counts:
            likely_next = pattern_counts[last_pattern].most_common(1)[0][0]
            predicted_move = counter_move(likely_next)

    # --- Strategy 3: Randomize occasionally to avoid being predictable ---
    if random.random() < 0.1:
        predicted_move = random.choice(moves)

    return predicted_move