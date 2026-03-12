from RPS import player
from RPS_game import play, quincy, r2d2, terminator, hal9000

# Play 1000 games against each bot
play(player, quincy, 1000, verbose=True)
play(player, r2d2, 1000, verbose=True)
play(player, terminator, 1000, verbose=True)
play(player, hal9000, 1000, verbose=True)