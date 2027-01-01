#Logica de comunicación WebSocket para el juego de Pong.
import json
from fastapi import WebSocket, WebSocketDisconnect


async def websocket_endpoint(websocket: WebSocket) -> None:
    """Handle a WebSocket connection."""
    await websocket.accept()

    try:
        while True:
            mensaje = await websocket.receive_text()
            datos = json.loads(mensaje)
            print(datos)
            print(datos["left_direction"])
            print(datos["right_direction"])

            respuesta = {
                "status": "ok",
                "message": "Datos recibidos correctamente"
            }

            await websocket.send_text(json.dumps(respuesta))
    except WebSocketDisconnect:
        print("Cliente desconectado")