"""Main game controller for Catch the Turtle."""

import random
import turtle

from .scoreboard import Scoreboard
from .settings import (
    BG_COLOR,
    GAME_TIME,
    MOVE_INTERVAL_MS,
    TICK_INTERVAL_MS,
    X_COORDINATES,
    Y_COORDINATES,
)
from .target_turtle import TargetTurtle


class CatchTheTurtleGame:
    def __init__(self):
        self.screen = turtle.Screen()
        self.screen.title("Catch the Turtle")
        self.screen.bgcolor(BG_COLOR)

        self.scoreboard = Scoreboard(self.screen)
        self.targets = self._build_targets()
        self.game_over = False

    def _build_targets(self):
        targets = []
        for x in X_COORDINATES:
            for y in Y_COORDINATES:
                targets.append(TargetTurtle(x, y, on_click=self._on_target_click))
        return targets

    def _on_target_click(self):
        if self.game_over:
            return
        self.scoreboard.increase_score()

    def _hide_all_targets(self):
        for t in self.targets:
            t.hideturtle()

    def _show_random_target(self):
        if self.game_over:
            return
        self._hide_all_targets()
        random.choice(self.targets).showturtle()
        self.screen.ontimer(self._show_random_target, MOVE_INTERVAL_MS)

    def _tick_countdown(self, time_left):
        if time_left > 0:
            self.scoreboard.draw_time(time_left)
            self.screen.ontimer(
                lambda: self._tick_countdown(time_left - 1), TICK_INTERVAL_MS
            )
        else:
            self._end_game()

    def _end_game(self):
        self.game_over = True
        for t in self.targets:
            t.disable_click()
        self._hide_all_targets()
        self.screen.update()
        self.scoreboard.draw_game_over()

    def _restart(self):
        if not self.game_over:
            return
        self.scoreboard.reset()
        for t in self.targets:
            t.enable_click()
        self.game_over = False
        self._show_random_target()
        self._tick_countdown(GAME_TIME)

    def run(self):
        turtle.tracer(0)
        self._hide_all_targets()
        self._show_random_target()
        self._tick_countdown(GAME_TIME)
        turtle.tracer(1)
        self.screen.listen()
        self.screen.onkey(self._restart, "r")
        turtle.mainloop()
