from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from app.routers import health, intersections
from app.ws.ws_manager import manager
from app.settings import settings

app = FastAPI(title="Traffic Backend API")

app.include_router(health.router)
app.include_router(intersections.router)

@app.websocket("/ws/{topic}")
async def websocket_endpoint(websocket: WebSocket, topic: str):
    """
    WebSocket endpoint to subscribe to real-time topics (e.g., intersection:123)
    Example: ws://localhost:8000/ws/updates:intersection:intersection_id
    """
    await manager.connect(topic, websocket)
    try:
        while True:
            # keep connection alive; client can send pings or control messages
            data = await websocket.receive_text()
            # optional: handle incoming messages if needed
            await websocket.send_text(f"pong: {data}")
    except WebSocketDisconnect:
        manager.disconnect(topic, websocket)