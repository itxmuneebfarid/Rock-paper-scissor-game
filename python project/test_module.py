# test_module.py
from RPS import player
from RPS_game import play, quincy, r2d2, terminator, hal9000

def test_player_vs_bots():
    bots = [quincy, r2d2, terminator, hal9000]
    for bot in bots:
        p1_score, p2_score = play(player, bot, 100, verbose=False)
        assert p1_score >= 60, f"Player failed against {bot.__name__}"

if __name__ == "__main__":
    test_player_vs_bots()
    print("All tests passed!")