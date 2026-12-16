import websocket
import json

# Define the WebSocket URL
ws_url = 'ws://127.0.0.1:5077/socket.io/?transport=websocket'

# Connect to the WebSocket server
ws = websocket.create_connection(ws_url)

# Define the 'join' event
join_event = {'name': 'join', 'args': [{'room': 'default'}]}

# Send the 'join' event
ws.send(json.dumps(join_event))

# Receive and print the server's response
response = ws.recv()
print(response)

# Close the WebSocket connection
ws.close()
