// Almacena las teclas pulsadas: evita almacenar una misma tecla varias veces.
const keysPressed = new Set();

// Escucha los eventos de teclado para detectar cuándo se pulsan las teclas
window.addEventListener("keydown", (event) => {
    // event.key obtiene la tecla pulsada
    keysPressed.add(event.key.toLowerCase());   
});

// Escucha los eventos de teclado para detectar cuándo se liberan las teclas
window.addEventListener("keyup", (event) => {
    keysPressed.delete(event.key.toLowerCase());
});

// Comprueba si una tecla está pulsada.
function isKeyPressed(key) {
    // Devuelve true si la tecla está pulsada, false en caso contrario
    return keysPressed.has(key.toLowerCase());
}

// Determina la dirección de cada jugador.
function getPlayerDirection(upKey, downKey) {
    if (isKeyPressed(upKey)) {
        return -1;
    }
    if (isKeyPressed(downKey)) {
        return 1;
    }
    return 0;
}