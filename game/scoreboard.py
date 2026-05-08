"""On-screen HUD: score, countdown and game-over text."""

import turtle

from .settings import FONT, TEXT_COLOR


class Scoreboard:
    def __init__(self, screen):
        self.screen = screen
        self.score = 0

        top_y = screen.window_height() / 2 * 0.9
        self.score_writer = self._build_writer(0, top_y)
        self.timer_writer = self._build_writer(0, top_y - 40)
        self.hint_writer = self._build_writer(0, top_y - 80)

        self.draw_score()

    @staticmethod
    def _build_writer(x, y):
        writer = turtle.Turtle()
        writer.hideturtle()
        writer.penup()
        writer.color(TEXT_COLOR)
        writer.goto(x, y)
        return writer

    def increase_score(self):
        self.score += 1
        self.draw_score()

    def draw_score(self):
        self.score_writer.clear()
        self.score_writer.write(f"Score: {self.score}", align="center", font=FONT)

    def draw_time(self, time_left):
        self.timer_writer.clear()
        self.timer_writer.write(f"Time: {time_left}", align="center", font=FONT)

    def draw_game_over(self):
        self.timer_writer.clear()
        self.timer_writer.write("GAME OVER!", align="center", font=FONT)
        self.hint_writer.clear()
        self.hint_writer.write("Press R to play again", align="center", font=FONT)

    def reset(self):
        self.score = 0
        self.hint_writer.clear()
        self.timer_writer.clear()
        self.draw_score()
