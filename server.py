from websockets import serve
import asyncio
from pydantic import BaseModel, ValidationError

class InputList(BaseModel):
    param1: str
    param2: str

async def add_numbers(websocket):
    while True:
        try:
            message = await websocket.recv()
            try:
                number = InputList.model_validate_json(message)
            except ValidationError:
                await websocket.send("Error: Invalid input format.")
                continue
            result = int(number.param1) + int(number.param2)
            await websocket.send(str(result))
            print(f"Sent back: {result}")
        except ValueError:
            await websocket.send("Error: Please send a comma-separated list of integers.")
            print(f"Sent back: an Error")


async def main():
    async with serve(add_numbers, "", 8000) as server:
        await server.serve_forever()


if __name__ == "__main__":
    asyncio.run(main())