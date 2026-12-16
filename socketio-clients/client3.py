import socketio

sio = socketio.Client()

# @sio.event
# def connect():
#     print('Connected to server')
#     sio.emit('message', 'Hello, server!')
# room="default"

@sio.event
def message(data):
    print('Received message:', data)

sio.connect('https://chat-app-ai-0f3137186ffa.herokuapp.com:5077')
# sio.emit('join', {'room': room})
sio.wait()
