from client import NumbersProcedureCall
import asyncio

workClient = NumbersProcedureCall("localhost", 8000, param1_range=[1, 1000000000], param2_range=[1, 10000000000])

calc: str = ""

while True:
    result1 = asyncio.run(workClient.execute_rpc())
    print("---- Retrieved " + str(result1['result']) + " from async call of type " + result1['method'] + " ----")
    assert result1["param1"] + result1["param2"] == result1["result"], "Wrong result of addition"
    if result1['error'] != None:
        print(result1['error'])
        break

    result2 = asyncio.run(workClient.execute_rpc("multiply_numbers"))
    print("---- Retrieved " + str(result2['result']) + " from async call of type " + result2['method'] + "----")
    assert result2["param1"] * result2["param2"] == result2["result"], "Wrong result of multiplication"
    if result2['error'] != None:
        print(result2['error'])
        break