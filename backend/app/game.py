import random

from .models import Ball, Paddle
from .config import GAME_WIDTH, GAME_HEIGHT, PHYSICS_STEPS


class Game:
    """Container for the ball and paddles that make up a Pong game."""

    def __init__(self) -> None:
        """Initialize the game with a ball and two paddles."""
        self.ball = Ball(GAME_WIDTH / 2, GAME_HEIGHT / 2, 8, 300, 180)
        self.left_paddle = Paddle(20, 200, 12, 100, 400)
        self.right_paddle = Paddle(GAME_WIDTH - 20 - 12, 200, 12, 100, 400)
        self.left_score = 0                 # puntos del jugador izquierdo
        self.right_score = 0                # puntos del jugador derecho
        self.speed_multiplier = 1.0         # velocidad actual respecto a la velocidad base
        self.speed_increment = 1.1          # factor de incremento del 10 %
        self.max_speed_multiplier = 2.0     # límite de incremento, el doble de la velocidad base

    def update(self, delta_time: float, left_direction: int, right_direction: int) -> None:
        """Update the game state."""
        # delta_time: tiempo transcurrido desde la última actualización, expresado en segundos.
        # left_direction: dirección de la pala izquierda (-1, 0, 1).
        # right_direction: dirección de la pala derecha (-1, 0, 1).
        step_time = delta_time / PHYSICS_STEPS
        
        for _ in range(PHYSICS_STEPS):
            self.ball.move(step_time)
            self.left_paddle.move(left_direction, step_time)
            self.right_paddle.move(right_direction, step_time)
            self.check_wall_collision()
            self.check_paddle_collision()
        
        self.check_score()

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

    def check_paddle_collision(self) -> None:
        """Check and handle collisions between the ball and paddles."""
        # obtener los límites de la pelota
        ball_left = self.ball.x - self.ball.radius
        ball_right = self.ball.x + self.ball.radius
        ball_top = self.ball.y - self.ball.radius
        ball_bottom = self.ball.y + self.ball.radius
        
        # obtener los límites de la pala izquierda
        paddle_left = self.left_paddle.x
        paddle_right = self.left_paddle.x + self.left_paddle.width
        paddle_top = self.left_paddle.y
        paddle_bottom = self.left_paddle.y + self.left_paddle.height
        
        # detectar la colisión con la pala izquierda
        if (
            self.ball.vx < 0    # la pelota se aproxima a la pala izquierda
            and ball_right >= paddle_left
            and ball_left <= paddle_right
            and ball_bottom >= paddle_top
            and ball_top <= paddle_bottom
        ):
            self.ball.vx *= -1    
            factor = self.calculate_bounce_angle(self.left_paddle)
            self.increase_ball_speed()
            self.ball.vy = self.calculate_bounce_velocity(factor)
            # corregir la posición después del rebote    
            self.ball.x = paddle_right + self.ball.radius
        
        # obtener los límites de la pala derecha
        right_paddle_left = self.right_paddle.x
        right_paddle_right = self.right_paddle.x + self.right_paddle.width
        right_paddle_top = self.right_paddle.y
        right_paddle_bottom = self.right_paddle.y + self.right_paddle.height
        
        # detectar la colisión con la pala derecha
        if (
            self.ball.vx > 0    # la pelota se aproxima a la pala derecha
            and ball_right >= right_paddle_left
            and ball_left <= right_paddle_right
            and ball_bottom >= right_paddle_top
            and ball_top <= right_paddle_bottom
        ):
            self.ball.vx *= -1
            factor = self.calculate_bounce_angle(self.right_paddle)
            self.increase_ball_speed()
            self.ball.vy = self.calculate_bounce_velocity(factor)
            self.ball.x = right_paddle_left - self.ball.radius

    def reset_ball(self) -> None:
        """Reset the ball to the center of the game area."""
        self.ball.x = GAME_WIDTH / 2
        self.ball.y = GAME_HEIGHT / 2
        self.ball.vx = 300 * random.choice([-1, 1]) 
        self.ball.vy = 180 * random.choice([-1, 1])
        self.speed_multiplier = 1.0

    def check_score(self) -> None:
        """Check if a player scores a point."""
        # calcular los bordes izquierdo y derecho de la pelota
        ball_left = self.ball.x - self.ball.radius
        ball_right = self.ball.x + self.ball.radius        
        # detectar el punto del jugador derecho
        if ball_right < 0:
            self.right_score += 1
            self.reset_ball()
        # detectar el punto del jugador izquierdo
        if ball_left > GAME_WIDTH:
            self.left_score += 1
            self.reset_ball()

    def calculate_bounce_angle(self, paddle: Paddle) -> float:
        """Calculate the bounce factor based on where the ball hits the paddle."""
        # calculamos el centro vertical de la pala
        paddle_center = paddle.y + paddle.height / 2
        # calculamos la distancia entre el centro de la pelota y el centro de la pala
        impact = self.ball.y - paddle_center
        # factor: normalizamos la distancia para obtener un valor relativo
        factor = impact / (paddle.height / 2)
        # limitamos el factor de impacto: nunca sera inferior a -1 ni superior a 1
        factor = max(-1, min(1, factor))
        return factor

    def calculate_bounce_velocity(self, factor: float) -> float:
        """Calculate the vertical velocity based on the bounce factor."""
        max_vertical_speed = 400
        return factor * max_vertical_speed * self.speed_multiplier   

    def increase_ball_speed(self) -> None:
        """Increase the ball speed progressively after each paddle collision."""
        # guardamos el multiplicador anterior
        previous_multiplier = self.speed_multiplier

        # calculamos el nuevo multiplicador
        self.speed_multiplier = min(
            self.speed_multiplier * self.speed_increment,
            self.max_speed_multiplier
        )

        # calculamos el incremento real
        actual_increment = self.speed_multiplier / previous_multiplier

        # aplicamos el incremento a la velicidad horizontal
        self.ball.vx *= actual_increment

    def get_state(self) -> dict:
        """Return the current state of the game."""
        return {
            "ball": self.ball.to_dict(),
            "left_paddle": self.left_paddle.to_dict(),
            "right_paddle": self.right_paddle.to_dict(),
            "left_score": self.left_score,
            "right_score": self.right_score
        }