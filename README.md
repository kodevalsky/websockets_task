# Python WebSocket RPC System

This project implements a lightweight Remote Procedure Call (RPC) system using Python websockets. It demonstrates a client-server architecture where a client generates random numbers and requests arithmetic operations (addition and multiplication), and a server processes these requests asynchronously, validates the input, and returns the results.

## 📂 Project Structure

The project consists of three main files:

### 1. `server.py` (The Service Host)

**Role:** Acts as the WebSocket server.

**Functionality:**

- Listens on a specified port (default: `8000`).
- Validates incoming JSON data using Pydantic models (`InputList`).
- Performs arithmetic operations (`add_numbers`, `multiply_numbers`).
- Includes logging via `loguru` for debugging and tracking requests.
- Handles errors and connection closures gracefully.

### 2. `client.py` (The Requestor)

**Role:** Acts as the WebSocket client library.

**Functionality:**

- `NumbersProcedureCall`: A class that manages the connection lifecycle.
- Generates two random integers within a user-defined range.
- Serializes data to JSON and sends it to the server.
- Waits for and returns the server's response.
- Supports two methods: `add_numbers` and `multiply_numbers`.

### 3. `demo.py` (The Driver)

**Role:** An implementation script to demonstrate the system in action.

**Functionality:**

- Instantiates the `NumbersProcedureCall` client.
- Runs an infinite loop using `asyncio`.
- Alternates between requesting addition and multiplication.
- Asserts that the returned server result matches the local mathematical expectation (integration testing).

## 🛠️ Prerequisites & Installation

To run this project, you need Python installed along with the following external libraries:

- `websockets`
- `pydantic`
- `loguru`

You can install them using pip:

```bash
pip install websockets pydantic loguru
```

## 🚀 Usage

To run the RPC system, you need to run the server and the client/demo in separate terminal instances.

### Step 1: Start the Server

Open a terminal and run:

```bash
python server.py
```

The server will start listening on `localhost:8000`.

### Step 2: Run the Demo Client

Open a second terminal and run:

```bash
python demo.py
```

**Expected Output:**

The `demo.py` script will begin sending requests. You will see output indicating the results of the calculations and successful validation assertions.

```
---- Retrieved 550 from async call of type add_numbers ----
---- Retrieved 50000 from async call of type multiply_numbers ----
...
```

## ⚙️ Technical Details

### Communication Protocol
The system uses a JSON-based protocol over WebSockets.

**Request Format:**

```json
{
  "method": "add_numbers",
  "param1": 10,
  "param2": 20
}
```

**Response Format:**

```json
{
  "result": 30,
  "error": null
}
```

### Error Handling

**Validation:** The server uses `Pydantic` to ensure `param1` and `param2` are integers and `method` is a valid enum member. If validation fails, an error message is returned in the JSON payload.

**Connection:** Both client and server handle `ConnectionClosed` exceptions to ensure the program doesn't crash if one side disconnects abruptly.