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

sio.connect('http://127.0.0.1:5077')
# sio.emit('join', {'room': room})
sio.wait()
