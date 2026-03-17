from fastapi import WebSocket


connections = {}


async def chat_socket(websocket: WebSocket, user_id: str):

    await websocket.accept()

    connections[user_id] = websocket

    while True:

        data = await websocket.receive_text()

        target_user = data["target"]

        if target_user in connections:
            await connections[target_user].send_text(data)