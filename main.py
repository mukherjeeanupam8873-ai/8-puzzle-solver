from ui import PuzzleUI
from solver import a_star_with_manhattan_heuristic, shuffler
SHUFFLE_BY = 60
START = shuffler(SHUFFLE_BY)


def shuffle():
    return shuffler(SHUFFLE_BY)


def solve(state):
    return a_star_with_manhattan_heuristic(state)


ui = PuzzleUI(START)
ui.loop(shuffle, solve)
