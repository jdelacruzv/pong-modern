import json
import asyncio
from fastapi import WebSocket, WebSocketDisconnect
from .game import Game
from .config import TICK_RATE


async def websocket_endpoint(websocket: WebSocket) -> None:
    """Handle a WebSocket connection."""
    await websocket.accept()

    juego = Game()
    left_direction = 0
    right_direction = 0

    # coroutine que espera mensajes del navegador y actualiza las direcciones
    async def receive_controls():
        # nonlocal indica que se quiere modificar las variables originales
        nonlocal left_direction, right_direction

        while True:
            mensaje = await websocket.receive_text()
            datos = json.loads(mensaje)

            # actualiza las direcciones que utilizará la simulación
            left_direction = datos["left_direction"]
            right_direction = datos["right_direction"]

    # coroutine que actualiza el motor y envía el estado aproximadamente 60 veces por segundo
    async def game_loop():
        while True:
            juego.update(1 / TICK_RATE, left_direction, right_direction)

            estado = juego.get_state()
            await websocket.send_text(json.dumps(estado))

            await asyncio.sleep(1 / TICK_RATE)

    # programa cada coroutine y nos devuelve un objeto tarea
    tarea_controles = asyncio.create_task(receive_controls())
    tarea_juego = asyncio.create_task(game_loop())

    try:
        # espera que ambas tarea progresen concurrentemente
        await asyncio.gather(tarea_controles, tarea_juego)

    except WebSocketDisconnect:
        print("Cliente desconectado")

    finally:
        tarea_controles.cancel()
        tarea_juego.cancel()
        # espera a que ambas terminen de cancelarse
        await asyncio.gather(
            tarea_controles,
            tarea_juego,
            return_exceptions=True
        )