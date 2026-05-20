import asyncio
import websockets

name = input("Whats your name: ")

async def send(ws):
    while True:
        msg = input("> ")
        await ws.send(msg)

async def recieve(ws):
    while True:
        msg = await ws.recv()
        print(f"Node: {msg}")

async def chat():
    url = "ws://192.168.0.180:8765"
    
    async with websockets.connect(url) as ws:
        print("Connected to server")
        
        await ws.send("NAME:"+name)
        
        await asyncio.gather(
            send(ws),
            recieve(ws)
        )
        
        
asyncio.run(chat())