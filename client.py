import asyncio 
from websockets.exceptions import ConnectionClosed
import websockets
import json

async def generate_two_numbers():
    import random
    num1 = str(random.randint(1, 100))
    num2 = str(random.randint(1, 100))
    return num1, num2


async def producer_handler(websocket):
    try:
        message = await generate_two_numbers()
        to_be_sent = json.dumps({"param1" : message[0], "param2": message[1]})
        print(to_be_sent)
        await websocket.send(to_be_sent)
    except ConnectionClosed:
        await websocket.close()

async def consumer_handler(websocket):
    try:
        response = await websocket.recv()
        print(f"Received response: {response}")
    except ConnectionClosed:
        await websocket.close()


async def main():
    websocket = await asyncio.wait_for(websockets.connect("ws://localhost:8000"), timeout=5)
    await producer_handler(websocket)
    await consumer_handler(websocket)


if __name__ == "__main__":
    asyncio.run(main())



