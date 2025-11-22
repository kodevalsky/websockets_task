from websockets.exceptions import ConnectionClosed 
from websockets import connect 
from json import dumps, loads
from random import randint

class NumbersProcedureCall():
    def __init__(self, connection_address: str, connection_port: int, param1_range: list[int] = [1, 100], param2_range: list[int] = [1, 100]):
        self.connection_address: str = connection_address
        self.connection_port: int = connection_port
        if len(param1_range) != 2 or len(param2_range) != 2 or param1_range[0] > param1_range[1] or param2_range[0] > param2_range[1]:
            raise ValueError("Two integer type values have to be passed to the list to define the paramter range, where the first value has to be lower than the second one")
        self.param1_range: int = param1_range
        self.param2_range: int = param2_range
        self.num1: int = 0
        self.num2: int = 0
        
    def __generate_two_numbers(self) -> list:
        self.num1 = randint(self.param1_range[0], self.param1_range[1])
        self.num2 = randint(self.param2_range[0], self.param2_range[1])
        return self.num1, self.num2

    async def __producer_handler(self, websocket, method) -> None:
        try:
            message = self.__generate_two_numbers()
            to_be_sent = dumps({"method": method, "param1" : message[0], "param2": message[1]})
            await websocket.send(to_be_sent)
            print("---- Message sent successfully ----\nParameters sent: " + str(message[0]) + ", " + str(message[1]))
        except ConnectionClosed:
            await websocket.close()

    async def __consumer_handler(self, websocket) -> dict | None:
        try:
            response = await websocket.recv()
            print("---- Received the response ----")
            return loads(response)
        except ConnectionClosed:
            await websocket.close()
            return
        
    async def execute_rpc(self, method: str = "add_numbers") -> dict | ValueError:
        if method not in ["add_numbers", "multiply_numbers"]:
            return ValueError("Possible methods include add_numbers and multiply_numbers")
        async with connect("ws://" + self.connection_address + ":" + str(self.connection_port)) as websocket:
            await self.__producer_handler(websocket, method=method)
            result = await self.__consumer_handler(websocket)
            return {"result": result['result'], "param1": self.num1, "param2": self.num2, "error": result['error'], "method": method}