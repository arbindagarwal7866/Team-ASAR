from typing import Dict, List
from fastapi import WebSocket

class ConnectionManager:
    def __init__(self):
        self.active: Dict[str, List[WebSocket]] = {}

    async def connect(self, topic: str, websocket: WebSocket):
        await websocket.accept()
        if topic not in self.active:
            self.active[topic] = []
        self.active[topic].append(websocket)

    def disconnect(self, topic: str, websocket: WebSocket):
        if topic in self.active and websocket in self.active[topic]:
            self.active[topic].remove(websocket)

    async def broadcast(self, topic: str, message: dict):
        conns = self.active.get(topic, [])
        for ws in conns:
            try:
                await ws.send_json(message)
            except:
                # ignore broken connections
                pass

manager = ConnectionManager()