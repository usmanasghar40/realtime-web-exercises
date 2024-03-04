import socketio

sio = socketio.Client()

@sio.event
def connect():
    print('Connected to server')
    sio.emit('message', {'message': "Hi, my name is usman", 'room': room})
room='default'
@sio.event
def message(data):
    print(data)


sio.connect('http://127.0.0.1:5077')
sio.emit('join', {'room': room})
sio.wait()
