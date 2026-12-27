from .models import Ball, Paddle
from .config import GAME_WIDTH, GAME_HEIGHT


class Game:
    """Container for the ball and paddles that make up a Pong game."""

    def __init__(self):
        self.ball = Ball(GAME_WIDTH / 2, GAME_HEIGHT / 2, 8, 300, 180)
        self.left_paddle = Paddle(20, 200, 12, 100, 400)
        self.right_paddle = Paddle(GAME_WIDTH - 20 - 12, 200, 12, 100, 400)
