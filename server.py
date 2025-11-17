from websockets import serve
from websockets.exceptions import ConnectionClosed
from pydantic import BaseModel, ValidationError
import asyncio


# Changed InputList to use int types for param1 and param2
class InputList(BaseModel):
    param1: int
    param2: int

async def add_numbers(websocket):
    while True:
        try:
            message = await websocket.recv()
            try:
                number = InputList.model_validate_json(message)
            except ValidationError:
                await websocket.send("Error: Invalid input format.")
                continue
            result = number.param1 + number.param2 # Deleted unnecessary type casting to string
            await websocket.send(str(result))
            print(f"Sent back: {result}")
        # Changed the error type to ConnectionClosed to match the client
        except ConnectionClosed:
            print(f"Connection has been closed.")


async def main():
    async with serve(add_numbers, "", 8000) as server:
        await server.serve_forever()


if __name__ == "__main__":
    asyncio.run(main())