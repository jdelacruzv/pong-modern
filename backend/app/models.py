from dataclasses import dataclass


# dataclass: permite crear clases destinadas principalmente a almacenar datos.
@dataclass
class Ball:
    """Represent the state and velocity of the game ball (pelota)."""

    # almacenan su posición.
    x: float
    y: float
    # almacena su tamaño.
    radius: float
    # almacenan su velocidad horizontal y vertical.
    vx: float
    vy: float

    def move(self, delta_time: float) -> None:
        """Move the ball according to its velocity and elapsed time."""
        self.x += self.vx * delta_time
        self.y += self.vy * delta_time


@dataclass
class Paddle:
    """Represent the state and movement speed of a game paddle (palas)."""

    x: float
    y: float
    width: float
    height: float
    speed: float
