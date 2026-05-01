import pygame as pg
import sys
from typing import List, Tuple
from solver import a_star_with_manhattan_heuristic

State = Tuple[Tuple[int, int, int],
              Tuple[int, int, int],
              Tuple[int, int, int]]

computer_involved = False
GOAL = ((1, 2, 3),
        (4, 5, 6),
        (7, 8, 0))

WIDTH, HEIGHT = 600, 650
TILE = 100
MARGIN = 8

BOARD_SIZE = 3

BOARD_W = BOARD_SIZE * TILE + (BOARD_SIZE - 1) * MARGIN
LEFT = int((WIDTH - BOARD_W) // 2)
TOP = 100  # keep as you like

BG = (92, 64, 51)          # dark wood table
TILE_COLOR = (181, 136, 99)  # light wood tile
TEXT = (40, 25, 15)        # dark engraved look
BTN = (205, 164, 120)      # polished wood button


def get_blank_pos_from(state):
    for i in range(3):
        for j in range(3):
            if state[i][j] == 0:
                return i, j


class PuzzleUI:
    def __init__(self, start_state: State):
        pg.init()
        self.screen = pg.display.set_mode((WIDTH, HEIGHT))
        pg.display.set_caption("8 Puzzle Solver")

        self.clock = pg.time.Clock()
        self.font = pg.font.SysFont("Arial", 48)
        self.btn_font = pg.font.SysFont("Arial", 28)

        self.state = start_state
        self.undo = []
        self.redo = []

        self.shuffle_btn = pg.Rect(90, 30, 160, 50)
        self.solve_btn = pg.Rect(350, 30, 160, 50)
        self.hint_btn = pg.Rect(WIDTH // 2 - 25, 35, 50, 50)
        self.undo_btn = pg.Rect(150, 450, 100, 40)
        self.redo_btn = pg.Rect(350, 450, 100, 40)

        self.steps = 0
        self.optimal_steps = len(a_star_with_manhattan_heuristic(self.state)) - 1
        self.optimal_original = self.optimal_steps

        self.start_time = None
        self.elapsed = 0
        self.timer_running = False

    # -----------------------
    # DRAWING
    # -----------------------

    def draw(self):
        self.screen.fill(BG)
        self.draw_buttons()
        self.draw_board()
        self.draw_steps()
        if self.timer_running:
            self.elapsed = pg.time.get_ticks() - self.start_time
        pg.display.flip()

    def draw_board(self):
        for i in range(3):
            for j in range(3):
                val = self.state[i][j]

                x = LEFT + j * (TILE + MARGIN)
                y = TOP + i * (TILE + MARGIN)

                rect = pg.Rect(x, y, TILE, TILE)

                if val != 0:
                    pg.draw.rect(self.screen, TILE_COLOR, rect, border_radius=12)
                    pg.draw.rect(self.screen, (120, 85, 60), rect, 3, border_radius=12)
                    text = self.font.render(str(val), True, TEXT)
                    self.screen.blit(text, text.get_rect(center=rect.center))

    def draw_buttons(self):
        pg.draw.rect(self.screen, BTN, self.shuffle_btn, border_radius=8)
        pg.draw.rect(self.screen, BTN, self.solve_btn, border_radius=8)
        pg.draw.rect(self.screen, BTN, self.hint_btn, border_radius=25)
        pg.draw.rect(self.screen, BTN, self.undo_btn, border_radius=8)
        pg.draw.rect(self.screen, BTN, self.redo_btn, border_radius=8)

        s = self.btn_font.render("Shuffle", True, (0, 0, 0))
        v = self.btn_font.render("Solve", True, (0, 0, 0))
        q = self.btn_font.render("?", True, (0, 0, 0))
        u = self.btn_font.render("Undo", True, (0, 0, 0))
        r = self.btn_font.render("Redo", True, (0, 0, 0))

        self.screen.blit(u, u.get_rect(center=self.undo_btn.center))
        self.screen.blit(r, r.get_rect(center=self.redo_btn.center))
        self.screen.blit(q, q.get_rect(center=self.hint_btn.center))
        self.screen.blit(s, s.get_rect(center=self.shuffle_btn.center))
        self.screen.blit(v, v.get_rect(center=self.solve_btn.center))

    def format_time(self):
        total_ms = self.elapsed
        mins = total_ms // 60000
        secs = (total_ms % 60000) // 1000
        ms = total_ms % 1000
        return mins, secs, ms

    def draw_steps(self):
        steps_text = self.btn_font.render(f"Steps: {self.steps}", True, (255, 255, 255))
        opt_text = self.btn_font.render(f"Optimal: {self.optimal_steps}", True, (255, 255, 255))

        mins, secs, ms = self.format_time()
        time_text = self.btn_font.render(
            f"Time: {mins:02d}:{secs:02d}:{ms:03d}",
            True, (255, 255, 255)
        )

        self.screen.blit(steps_text, (20, 575))
        self.screen.blit(opt_text, (200, 575))
        self.screen.blit(time_text, (400, 575))

    # -----------------------
    # INPUT
    # -----------------------
    def get_blank_pos(self):
        for i in range(3):
            for j in range(3):
                if self.state[i][j] == 0:
                    return i, j

    def pixel_to_grid(self, pos):
        mx, my = pos

        if my < TOP:
            return None

        col = int((mx - LEFT) // (TILE + MARGIN))
        row = int((my - TOP) // (TILE + MARGIN))

        if 0 <= row < 3 and 0 <= col < 3:
            return row, col
        return None

    def is_adjacent(self, r1, c1, r2, c2):
        return abs(r1 - r2) + abs(c1 - c2) == 1

    def swap_tiles(self, r, c, br, bc):
        board = [list(row) for row in self.state]
        board[r][c], board[br][bc] = board[br][bc], board[r][c]
        self.state = tuple(tuple(row) for row in board)

    def handle_events(self):
        hint_clicked = False
        shuffle_clicked = False
        solve_clicked = False
        undo_clicked = False
        redo_clicked = False

        for event in pg.event.get():
            if event.type == pg.QUIT:
                pg.quit()
                sys.exit()

            if event.type == pg.MOUSEBUTTONDOWN:
                if self.hint_btn.collidepoint(event.pos):
                    hint_clicked = True

                if self.shuffle_btn.collidepoint(event.pos):
                    shuffle_clicked = True

                elif self.solve_btn.collidepoint(event.pos):
                    solve_clicked = True

                elif self.undo_btn.collidepoint(event.pos):
                    undo_clicked = True

                elif self.redo_btn.collidepoint(event.pos):
                    redo_clicked = True

                else:
                    cell = self.pixel_to_grid(event.pos)
                    if cell:
                        r, c = cell
                        br, bc = self.get_blank_pos()

                        if self.is_adjacent(r, c, br, bc):

                            # Start timer if this is first move
                            if not self.timer_running:
                                self.start_time = pg.time.get_ticks()
                                self.timer_running = True

                            self.undo.append(self.state)
                            self.redo.clear()

                            self.swap_tiles(r, c, br, bc)
                            self.steps += 1

                            path = self.on_solve(self.state)
                            if path:
                                self.optimal_steps = len(path) - 1

        return shuffle_clicked, solve_clicked, hint_clicked, undo_clicked, redo_clicked

    def show_win_popup(self):
        self.timer_running = False
        overlay = pg.Surface((WIDTH, HEIGHT))
        overlay.set_alpha(180)
        overlay.fill(BG)

        big_font = pg.font.SysFont("Arial", 64, bold=True)
        small_font = pg.font.SysFont("Arial", 28)

        win_text = big_font.render("You Win!", True, (255, 255, 255))
        mins, secs, ms = self.format_time()
        step_text = small_font.render(
            f"Your steps: {self.steps}   Optimal: {self.optimal_original}   Time: {mins}:{secs}:{ms} minutes",
            True,
            (220, 220, 220)
        )

        win_rect = win_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 - 30))
        step_rect = step_text.get_rect(center=(WIDTH // 2, HEIGHT // 2 + 30))

        waiting = True
        while waiting:
            for event in pg.event.get():
                if event.type == pg.QUIT:
                    pg.quit()
                    sys.exit()
                if event.type == pg.MOUSEBUTTONDOWN or event.type == pg.KEYDOWN:
                    waiting = False

            self.screen.blit(overlay, (0, 0))
            self.screen.blit(win_text, win_rect)
            self.screen.blit(step_text, step_rect)
            pg.display.flip()

    # -----------------------
    # API YOU WILL CALL
    # -----------------------

    def update_state(self, new_state: State):
        self.state = new_state

    def animate(self, solution: List[State], delay=350):
        self.steps = 0
        for step in solution[1:]:
            self.state = step
            self.steps += 1
            self.draw()
            pg.time.delay(delay)

    def slide_animation(self, old_state, new_state, frames=10):
        r1, c1 = get_blank_pos_from(old_state)
        r2, c2 = get_blank_pos_from(new_state)

        moving_tile = old_state[r2][c2]

        start_x = LEFT + c2 * (TILE + MARGIN)
        start_y = TOP + r2 * (TILE + MARGIN)

        end_x = LEFT + c1 * (TILE + MARGIN)
        end_y = TOP + r1 * (TILE + MARGIN)

        for i in range(frames + 1):
            t = i / frames
            x = start_x + t * (end_x - start_x)
            y = start_y + t * (end_y - start_y)

            self.screen.fill(BG)
            self.draw_buttons()

            for r in range(3):
                for c in range(3):
                    if (r, c) != (r2, c2) and old_state[r][c] != 0:
                        px = LEFT + c * (TILE + MARGIN)
                        py = TOP + r * (TILE + MARGIN)
                        rect = pg.Rect(px, py, TILE, TILE)
                        pg.draw.rect(self.screen, TILE_COLOR, rect, border_radius=12)
                        txt = self.font.render(str(old_state[r][c]), True, TEXT)
                        self.screen.blit(txt, txt.get_rect(center=rect.center))

            rect = pg.Rect(x, y, TILE, TILE)
            pg.draw.rect(self.screen, TILE_COLOR, rect, border_radius=12)
            txt = self.font.render(str(moving_tile), True, TEXT)
            self.screen.blit(txt, txt.get_rect(center=rect.center))

            pg.display.flip()
            self.clock.tick(60)

    def loop(self, on_shuffle, on_solve):
        """
        on_shuffle -> function returning new state
        on_solve   -> function returning list of states (solution path)
        """
        global computer_involved
        self.on_solve = on_solve

        while True:
            self.clock.tick(60)

            shuffle, solve, hint, undo, redo = self.handle_events()
            if undo and self.undo:
                self.redo.append(self.state)  # save current
                self.state = self.undo.pop()  # go back
                self.steps = max(0, self.steps - 1)

                path = on_solve(self.state)
                if path:
                    self.optimal_steps = len(path) - 1
            if redo and self.redo:
                self.undo.append(self.state)  # save current
                self.state = self.redo.pop()  # go forward
                self.steps += 1

                path = on_solve(self.state)
                if path:
                    self.optimal_steps = len(path) - 1
            if hint:
                path = on_solve(self.state)
                if path and len(path) > 1:
                    self.slide_animation(self.state, path[1])
                    self.state = path[1]
                    self.steps += 1

                    new_path = on_solve(self.state)
                    if new_path:
                        self.optimal_steps = len(new_path) - 1

            if shuffle:
                self.state = on_shuffle()
                self.steps = 0
                self.undo.clear()
                self.redo.clear()

                self.elapsed = 0
                self.timer_running = False
                computer_involved = False

                path = on_solve(self.state)
                if path:
                    self.optimal_steps = len(path) - 1
                    self.optimal_original = self.optimal_steps

            if solve:
                computer_involved = True
                path = on_solve(self.state)
                if path:
                    self.animate(path)
                    self.timer_running = False
            if self.state == GOAL and not computer_involved:
                self.show_win_popup()
            self.draw()
