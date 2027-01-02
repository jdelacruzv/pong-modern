// Establece la conexión con el servidor Python.
const socket = new WebSocket("ws://127.0.0.1:8000/ws");

// Almacena el estado actual del juego.
let currentState = null;

// Almacena los estados recibidos desde Python.
const stateBuffer = [];

// Retraso de interpolación de 50 milisegundos.
const interpolationDelay = 50;

// Detecta cuándo se establece la conexión.
socket.addEventListener("open", () => {
    console.log("Conexión WebSocket establecida");
});

// Recibe los estados enviados por Python.
socket.addEventListener("message", (event) => {
    const state = JSON.parse(event.data);

    // Registra cuándo recibimos el estado.
    const timestamp = performance.now();

    // Introduce el estado y su instante de recepción.
    stateBuffer.push({
        state: state,
        timestamp: timestamp
    });

    // Limita el búfer a 10 estados.
    if (stateBuffer.length > 10) {
        // Elimina el primer elemento, es decir, el más antiguo.
        stateBuffer.shift();
    }
});

// Detecta cuándo se cierra la conexión.
socket.addEventListener("close", () => {
    console.log("Conexión WebSocket cerrada");
});

// Detecta errores de comunicación.
socket.addEventListener("error", (error) => {
    console.error("Error en WebSocket:", error);
});

// Envía las direcciones de movimiento al servidor Python.
function sendControls() {
    // Obtiene la direcciones de las palas.
    const leftDirection = getPlayerDirection("w", "s");
    const rightDirection = getPlayerDirection("arrowup", "arrowdown");
    // Crea un objeto JavaScript con ambas direcciones.
    const controls = {
        left_direction: leftDirection,
        right_direction: rightDirection
    };
    // Convierte el objeto JavaScript a JSON y lo envía al servidor.
    socket.send(JSON.stringify(controls));
}

// Envía los controles 60 veces por segundo.
setInterval(() => {
    // Compara que el estado de la conexión esté abierta.
    if (socket.readyState === WebSocket.OPEN) {
        sendControls();
    }
}, 1000 / 60); // Calcula aproximadamente 16,67 milisegundos.

// Calcula un estado intermedio entre dos estados del juego.
function interpolateState(previous, current, amount) {
    return {
        ball: {
            ...current.ball,
            x: lerp(previous.ball.x, current.ball.x, amount),
            y: lerp(previous.ball.y, current.ball.y, amount)
        },

        left_paddle: {
            ...current.left_paddle,
            y: lerp(previous.left_paddle.y, current.left_paddle.y, amount)
        },

        right_paddle: {
            ...current.right_paddle,
            y: lerp(previous.right_paddle.y, current.right_paddle.y, amount)
        },

        left_score: current.left_score,
        right_score: current.right_score
    };
}

// Busca y calcula el estado correspondiente al instante solicitado.
function getInterpolatedState(renderTime) {
    if (stateBuffer.length === 0) {
        return null;
    }

    // Recorre los estados buscando el intervalo adecuado.
    for (let i = 0; i < stateBuffer.length - 1; i++) {
        const previous = stateBuffer[i];
        const current = stateBuffer[i + 1];

        if (
            renderTime >= previous.timestamp &&
            renderTime <= current.timestamp
        ) {
            const amount =
                (renderTime - previous.timestamp) /
                (current.timestamp - previous.timestamp);

            return interpolateState(
                previous.state,
                current.state,
                amount
            );
        }
    }

    // Si el instante es anterior al primer estado.
    if (renderTime < stateBuffer[0].timestamp) {
        return stateBuffer[0].state;
    }

    // Si es posterior al último estado.
    return stateBuffer[stateBuffer.length - 1].state;
}

// Elimina los estados antiguos que ya no necesitamos.
function cleanStateBuffer(renderTime) {
    while (
        stateBuffer.length > 2 &&
        stateBuffer[1].timestamp < renderTime
    ) {
        stateBuffer.shift();
    }
}

// Bucle de animación del juego.
function animate() {
    // Calcula el instante que queremos representar.
    const renderTime = performance.now() - interpolationDelay;

    // Elimina los estados que ya no necesitamos.
    cleanStateBuffer(renderTime);

    // Obtiene el estado interpolado.
    const interpolatedState = getInterpolatedState(renderTime);

    // Dibuja si tenemos un estado disponible.
    if (interpolatedState !== null) {
        drawGame(interpolatedState);
    }

    // Programa el siguiente fotograma.
    requestAnimationFrame(animate);
}

// Inicia el bucle de animación.
requestAnimationFrame(animate);