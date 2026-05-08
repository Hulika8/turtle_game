"""A clickable turtle that the player tries to catch."""

import turtle

from .settings import GRID_SIZE, TURTLE_COLOR


class TargetTurtle(turtle.Turtle):
    def __init__(self, x, y, on_click):
        super().__init__()
        self._on_click = on_click
        self.penup()
        self.shape("turtle")
        self.shapesize(2, 2)
        self.color(TURTLE_COLOR)
        self.goto(x * GRID_SIZE, y * GRID_SIZE)
        self.enable_click()

    def enable_click(self):
        self.onclick(lambda _x, _y: self._on_click())

    def disable_click(self):
        self.onclick(None)
