"""
RL service placeholder.
This would accept state snapshots and return actions.
For now it listens to 'rl.request' and sends a dummy action to 'rl.action'.
"""
import asyncio, os, json, time
from aio_pika import connect_robust, Message

RABBITMQ_URL = os.getenv("RABBITMQ_URL", "amqp://guest:guest@rabbitmq:5672/")

async def main():
    conn = await connect_robust(RABBITMQ_URL)
    channel = await conn.channel()
    await channel.declare_queue("rl.request", durable=True)
    await channel.declare_queue("rl.action", durable=True)

    # demo: publish an action every 5s
    while True:
        action = {"intersection_id": "demo_x", "action": {"phase_durations": [30,10,25,10]}, "timestamp": time.time()}
        await channel.default_exchange.publish(
            Message(body=json.dumps(action).encode()),
            routing_key="rl.action"
        )
        print("Published dummy RL action")
        await asyncio.sleep(5)

if __name__ == "__main__":
    asyncio.run(main())