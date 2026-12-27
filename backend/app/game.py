from .models import Ball, Paddle
from .config import GAME_WIDTH, GAME_HEIGHT


class Game:
    """Container for the ball and paddles that make up a Pong game."""

    def __init__(self) -> None:
        """Initialize the game with a ball and two paddles."""
        self.ball = Ball(GAME_WIDTH / 2, GAME_HEIGHT / 2, 8, 300, 180)
        self.left_paddle = Paddle(20, 200, 12, 100, 400)
        self.right_paddle = Paddle(GAME_WIDTH - 20 - 12, 200, 12, 100, 400)

    def update(self, delta_time: float, left_direction: int, right_direction: int) -> None:
        """Update the game state."""
        # delta_time: tiempo transcurrido desde la última actualización, expresado en segundos.
        # left_direction: dirección de la pala izquierda (-1, 0, 1).
        # right_direction: dirección de la pala derecha (-1, 0, 1).
        self.ball.move(delta_time)
        self.left_paddle.move(left_direction, delta_time)
        self.right_paddle.move(right_direction, delta_time)
        self.check_wall_collision()

    def check_wall_collision(self) -> None:
        """Check and handle collisions with the top and bottom walls."""
        # Pared superior
        if self.ball.y - self.ball.radius <= 0:
            self.ball.vy *= -1                  # invierte la velocidad vertical (vy)
            self.ball.y = self.ball.radius      # corrige la posicion (y)
        # Pared inferior
        if self.ball.y + self.ball.radius >= GAME_HEIGHT:
            self.ball.vy *= -1
            self.ball.y = GAME_HEIGHT - self.ball.radius