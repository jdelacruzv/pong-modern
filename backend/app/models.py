from dataclasses import dataclass
from .config import GAME_HEIGHT


# dataclass: permite crear clases destinadas principalmente a almacenar datos.
@dataclass
class Ball:
    """Represent the state and velocity of the game ball (pelota)."""

    x: float            # posición horizontal
    y: float            # posición vertical
    radius: float       # tamaño
    vx: float           # velocidad horizontal
    vy: float           # velocidad vertical

    def move(self, delta_time: float) -> None:
        """Move the ball according to its velocity and elapsed time."""
        self.x += self.vx * delta_time
        self.y += self.vy * delta_time


@dataclass
class Paddle:
    """Represent the state and movement speed of a game paddle (palas)."""

    x: float            # posición horizontal
    y: float            # posición vertical
    width: float        # anchura 
    height: float       # altura
    speed: float        # velocidad en píxeles por segundo

    def move(self, direction: int, delta_time: float) -> None:
        """Move the paddle vertically and keep it inside the game area."""
        # Calcula el desplazamiento vertical de la pala
        self.y += direction * self.speed * delta_time
        # Impide que la pala salga de la pista
        self.y = max(0, min(self.y, GAME_HEIGHT - self.height))