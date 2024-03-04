import eventlet
import socketio
import os

sio = socketio.Server()
app = socketio.WSGIApp(sio, static_files={
    '/': {'content_type': 'text/html', 'filename': 'index.html'}
})

@sio.event
def connect(sid, environ):
    print('connect ', sid)

@sio.event
def my_message(sid, data):
    print('messagesss', data)
    sio.emit("my_message","Ok")

@sio.event
def disconnect(sid):
    print('disconnect ', sid)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5002))  # Get the PORT environment variable, default to 5002

    eventlet.wsgi.server(eventlet.listen(('', port)), app)