from websockets import serve
import asyncio
from pydantic import BaseModel, ValidationError
from enum import Enum
from json import dumps
import asyncio
from loguru import logger


class RPCType(str, Enum):
    ADD_NUMBERS="add_numbers"
    MULTIPLY_NUMBERS="multiply_numbers"

class InputList(BaseModel):
    param1: int
    param2: int
    method: RPCType


class NumbersProcedureServer():
    def __init__(self, connection_port: int, connection_address: str = '', enable_logging: bool = True):
        self.connection_address: str = connection_address
        self.connection_port: int = connection_port
        if enable_logging:
            logger.add("file_{time}.log")
        else:
            logger.disable(__name__)


    def __add_numbers(self, numbers) -> int:
        result = numbers.param1 + numbers.param2
        logger.debug("Added numbers value:" + str(result))
        return result

    def __multiply_numbers(self, numbers) -> int:
        result = numbers.param1 * numbers.param2
        logger.debug("Multiplied numbers value:" + str(result))
        return result

    async def __handle_message(self, websocket) -> None:
        try:
            message = await websocket.recv()
            logger.debug("Received Message:" + message)
            try:
                validated_message = InputList.model_validate_json(message)
                logger.debug("Input Message correctly validated: " + str(validated_message))
            except ValidationError:
                await websocket.send(dumps({"result": None, "error": "Invalid input format."}))
                logger.debug("Sent message: " + dumps({"result": None, "error": "Invalid input format."}))
                return
            if validated_message.method == RPCType.ADD_NUMBERS:
                result = self.__add_numbers(validated_message)
                logger.debug("Ran: " + str(RPCType.ADD_NUMBERS))
            elif validated_message.method == RPCType.MULTIPLY_NUMBERS:
                result = self.__multiply_numbers(validated_message)
                logger.debug("Ran: " + str(RPCType.MULTIPLY_NUMBERS))
            await websocket.send(dumps({"result": result, "error": None}))
            logger.debug("Sent:" + dumps({"result": result, "error": None}))

        except ConnectionClosed:
            logger.error("Error: Connection closed before message was received.")

    async def run_server(self):
        async with serve(self.__handle_message, self.connection_address, self.connection_port) as server:
            await server.serve_forever()
            logger.debug("Started the procedure call server")

if __name__ == "__main__":
    server = NumbersProcedureServer(8000, enable_logging = False)
    asyncio.run(server.run_server())