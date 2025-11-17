import asyncio 
from websockets.exceptions import ConnectionClosed
import websockets
import json
import random

# Changed this to int, since str doesn't make sense for addition
async def generate_two_numbers():
    num1 = random.randint(1, 100)
    num2 = random.randint(1, 100)
    return num1, num2

async def producer_handler(websocket):
    try:
        message = await generate_two_numbers()
        to_be_sent = json.dumps({"param1" : message[0], "param2": message[1]})
        await websocket.send(to_be_sent)
    except ConnectionClosed:
        await websocket.close()

async def consumer_handler(websocket):
    try:
        response = await websocket.recv()
        print(f"Received response: {response}")
    except ConnectionClosed:
        await websocket.close()

# Changed websocket definition to utilize the "with" statement for better resource management
async def main():
    async with websockets.connect("ws://localhost:8000") as websocket:
        await producer_handler(websocket)
        await consumer_handler(websocket)


if __name__ == "__main__":
    asyncio.run(main())



