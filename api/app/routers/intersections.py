from fastapi import APIRouter, WebSocket, Depends
from app.ws.ws_manager import manager
from typing import Optional

router = APIRouter(prefix="/api/v1")

@router.get("/intersections/{intersection_id}/metrics")
async def get_metrics(intersection_id: str, from_ts: Optional[str]=None, to_ts: Optional[str]=None):
    # placeholder: query DB / redis in real implementation
    return {"intersection": intersection_id, "metrics": [], "from": from_ts, "to": to_ts}

@router.post("/intersections/{intersection_id}/signal")
async def set_signal(intersection_id: str, payload: dict):
    # placeholder: publish to rabbitmq in real implementation
    # for now, echo back
    return {"status": "queued", "intersection": intersection_id, "payload": payload}