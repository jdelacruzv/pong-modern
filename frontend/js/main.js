// Establece la conexión con el servidor Python.
const socket = new WebSocket("ws://127.0.0.1:8000/ws");

// Detecta cuándo se establece la conexión.
socket.addEventListener("open", () => {
    console.log("Conexión WebSocket establecida");
});

// Recibe los estados enviados por Python.
socket.addEventListener("message", (event) => {
    const estado = JSON.parse(event.data);
    drawGame(estado);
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
    // obtiene la direcciones de las palas
    const leftDirection = getPlayerDirection("w", "s");
    const rightDirection = getPlayerDirection("arrowup", "arrowdown");
    // crea un objeto JavaScript con ambas direcciones
    const controls = {
        left_direction: leftDirection,
        right_direction: rightDirection
    };
    // Convierte el objeto JavaScript a JSON y lo envía al servidor
    socket.send(JSON.stringify(controls));
}

// Envía los controles 60 veces por segundo.
setInterval(() => {
    // compara que el estado de la conexión esté abierta
    if (socket.readyState === WebSocket.OPEN) {
        sendControls();
    }
}, 1000 / 60); // calcula aproximadamente 16,67 milisegundos