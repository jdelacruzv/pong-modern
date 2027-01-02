// Obtiene el elemento Canvas del documento HTML.
const canvas = document.getElementById("gameCanvas");

// Obtiene el contexto de dibujo en dos dimensiones.
const ctx = canvas.getContext("2d");

// Dibuja una pala en el Canvas.
function drawPaddle(x, y, width, height, color) {
    // Establece el color de la pala.
    ctx.fillStyle = color;
    // Define un rectángulo.
    ctx.fillRect(x, y, width, height);
}

// Dibuja la pelota en el Canvas.
function drawBall(x, y, radius, color) {
    ctx.fillStyle = color;
    // Comienza un nuevo trazado.
    ctx.beginPath();
    // Define un círculo.
    ctx.arc(x, y, radius, 0, Math.PI * 2);
    // Rellena el círculo.
    ctx.fill();
}

// Dibuja el estado completo del juego.
function drawGame(state) {
    // Limpia el contenido anterior del Canvas.
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    // Dibuja la pala izquierda.
    drawPaddle(
        state.left_paddle.x,
        state.left_paddle.y,
        state.left_paddle.width,
        state.left_paddle.height,
        "#22D3EE"
    );
    // Dibuja la pala derecha.
    drawPaddle(
        state.right_paddle.x,
        state.right_paddle.y,
        state.right_paddle.width,
        state.right_paddle.height,
        "#E879F9"
    );
    // Dibuja la pelota.
    drawBall(
        state.ball.x,
        state.ball.y,
        state.ball.radius,
        "#FFFFFF"
    );
}

// Calcula una posición intermedia entre dos valores.
function lerp(start, end, amount) {
    return start + (end - start) * amount;
}