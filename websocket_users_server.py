import asyncio

import websockets
from websockets import ServerConnection


async def handle_messages(websocket: ServerConnection):
    async for message in websocket:
        print(f"Получено сообщение от пользователя: {message}")

        for number in range(1, 6):
            await websocket.send(f"{number} Сообщение пользователя: {message}")


async def main():
    async with websockets.serve(handle_messages, "localhost", 8765) as server:
        print("WebSocket-сервер запущен на ws://localhost:8765")
        await server.serve_forever()


if __name__ == "__main__":
    asyncio.run(main())
