import asyncio
import json

import websockets


async def main():
    async with websockets.connect("ws://127.0.0.1:8000/ws") as websocket:
        datos = {
            "left_direction": 1,
            "right_direction": -1
        }

        # Enviamos los controles una sola vez
        await websocket.send(json.dumps(datos))

        # Recibimos cinco actualizaciones sin enviar más controles
        for numero in range(1, 6):
            respuesta = await websocket.recv()
            datos_respuesta = json.loads(respuesta)

            print(f"Actualización {numero}:")
            print("Pelota:", datos_respuesta["ball"])
            print("Pala izquierda:", datos_respuesta["left_paddle"]["y"])
            print("Pala derecha:", datos_respuesta["right_paddle"]["y"])


asyncio.run(main())