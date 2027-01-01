#Registro de rutas para la API.
from fastapi import FastAPI, WebSocket
from .websocket import websocket_endpoint


app = FastAPI()

@app.websocket("/ws")
async def websocket_route(websocket: WebSocket) -> None:
    """Handle WebSocket connections for the pong game."""
    await websocket_endpoint(websocket)