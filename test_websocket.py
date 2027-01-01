import asyncio
import json
import websockets


async def main():
    async with websockets.connect("ws://127.0.0.1:8000/ws") as websocket:
        datos = {
            "left_direction": 1,
            "right_direction": -1
        }

        mensaje = json.dumps(datos)

        await websocket.send(mensaje)

        respuesta = await websocket.recv()
        datos_respuesta = json.loads(respuesta)

        print(datos_respuesta)
        print(datos_respuesta["status"])
        print(datos_respuesta["message"])

asyncio.run(main())