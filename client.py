import socketio

sio = socketio.Client()
room = 'default'

@sio.event
def connect():
    print('Connected to server')
    try:
        sio.emit('message', {'message': "Hi, my name is usman", 'room': room})
        sio.emit('join', {'room': room})
    except Exception as e:
        print("Error emitting message or joining room:", e)

@sio.event
def message(data):
    print('Received message:', data)

try:
    # Adjust CORS headers according to the server's settings
    sio.connect('http://127.0.0.1:5000', headers={'Access-Control-Allow-Origin': '*'}) 
    sio.wait()
except Exception as e:
    print("Error connecting to server:", e)
