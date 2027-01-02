// Obtiene el elemento Canvas del documento HTML.
const canvas = document.getElementById("gameCanvas");

// Obtiene el contexto de dibujo en dos dimensiones.
const ctx = canvas.getContext("2d");

// Dibuja una pala con efecto luminoso en el canvas.
function drawPaddle(x, y, width, height, color) {
    // Establece el color de la pala.
    ctx.fillStyle = color;

    // Establece el color de la sombra.
    ctx.shadowColor = color;
    // Controla cuánto se difumina la sombra.
    ctx.shadowBlur = 15;

    // Define un rectángulo.
    ctx.fillRect(x, y, width, height);

    // Restablece la sombra.
    ctx.shadowBlur = 0;
}

// Dibuja la pelota con efecto luminoso.
function drawBall(x, y, radius, color) {
    ctx.fillStyle = color;

    // Configura el efecto luminoso.
    ctx.shadowColor = color;
    ctx.shadowBlur = 20;

    // Comienza un nuevo trazado.
    ctx.beginPath();
    // Define un círculo.
    ctx.arc(x, y, radius, 0, Math.PI * 2);
    // Rellena el círculo.
    ctx.fill();

    ctx.shadowBlur = 0;
}

// Dibuja el estado completo del juego.
function drawGame(state) {
    // Limpia el contenido anterior del Canvas.
    ctx.clearRect(0, 0, canvas.width, canvas.height);
    
    drawCenterLine()
    drawScore(state.left_score, state.right_score);
    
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

// Dibuja la línea central de la pista.
function drawCenterLine() {
    // Establece el color de la línea.
    ctx.strokeStyle = "#334155";
    // Establece su grosor.
    ctx.lineWidth = 2;
    // Establece 10 píxeles de línea y 10 de separación.
    ctx.setLineDash([10, 10]);
    
    // Comienza un nuevo trazado.
    ctx.beginPath();
    // Establece el punto inicial.
    ctx.moveTo(canvas.width / 2, 0);
    // Establece el punto final.
    ctx.lineTo(canvas.width / 2, canvas.height);
    // Dibuja el trazado. 
    ctx.stroke();
    // Restablece el trazado continuo para los siguientes dibujos.
    ctx.setLineDash([]);

    // Dibuja el círculo central de la pista.
    ctx.beginPath();

    ctx.arc(
        canvas.width / 2,
        canvas.height / 2,
        50,
        0,
        Math.PI * 2
    );

    ctx.strokeStyle = "#334155";
    ctx.lineWidth = 2;
    // Dibuja el contorno sin rellenar el interior.
    ctx.stroke();
}

// Dibuja el marcador de ambos jugadores.
function drawScore(leftScore, rightScore) {
    // Establece el color del texto.
    ctx.fillStyle = "#FFFFFF";
    // Define el grosor y tamaño de los números.
    ctx.font = "bold 40px Arial";
    // Centra el texto respecto a la coordenada indicada.
    ctx.textAlign = "center";

    // Dibuja el texto en el Canvas.
    ctx.fillText(leftScore, canvas.width / 2 - 60, 60);
    ctx.fillText(rightScore, canvas.width / 2 + 60, 60);
}