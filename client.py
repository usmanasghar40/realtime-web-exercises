import socketio

sio = socketio.Client()

@sio.event
def connect():
    print('connection established')

@sio.event
def my_message(data):
    print('message received with ', data)

@sio.event
def disconnect():
    print('disconnected from server')

sio.connect('https://chat-app-ai-674ed239b4ab.herokuapp.com/')
sio.emit("my_message","Hi")
sio.wait()