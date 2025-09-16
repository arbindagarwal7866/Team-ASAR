"""
Minimal CV worker placeholder.
In the final implementation this will:
 - read frames (rtsp or file)
 - run YOLOv5 inference
 - track via DeepSORT
 - publish JSON messages to RabbitMQ topic 'detections'
"""
import asyncio
import os
import json
import time
from aio_pika import connect_robust, Message

RABBITMQ_URL = os.getenv("RABBITMQ_URL", "amqp://guest:guest@rabbitmq:5672/")

async def main():
    connection = await connect_robust(RABBITMQ_URL)
    channel = await connection.channel()
    await channel.declare_queue("detections", durable=True)

    # demo loop: publish dummy detection every 2s
    while True:
        payload = {
            "camera_id": "demo_cam",
            "timestamp": time.time(),
            "track_id": "t-1",
            "class": "car",
            "bbox": [100,100,200,200],
            "confidence": 0.9
        }
        await channel.default_exchange.publish(
            Message(body=json.dumps(payload).encode()),
            routing_key="detections"
        )
        print("Published dummy detection")
        await asyncio.sleep(2.0)

if __name__ == "__main__":
    asyncio.run(main())