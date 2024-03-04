from flask import Flask, render_template
from flask_socketio import SocketIO, join_room,leave_room
import os
from openai import OpenAI
from flask_cors import CORS  # Import CORS
client=OpenAI(api_key=os.environ.get('OPENAI_API_KEY'))

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret!'
CORS(app)  # Enable CORS for all routes
socketio = SocketIO(app)
@app.route('/')
def index():
    return render_template('index.html')

@socketio.on('message')
def handle_message(message):
    room=message['room']
    messages=[]
    messages.append({"role":"system","content":"You're a helpful assistant. You're interacting with multiple users."})
    messages.append({"role":"user","content":f"{message['message']}"})    
    print('Received message///: ' , message)
    response= client.chat.completions.create(
        messages=messages,
        model='gpt-4',
        max_tokens=800,
        stream=True
    )

    for chunk in response:

        message=chunk.choices[0].delta.content
        socketio.emit('message', {"text":message},room=room)


@socketio.on('join')
def join(data):
    room = data['room']
    join_room(room)
    print(f"User joined room: {room}")

@socketio.on('leave')
def leave(data):
    room = data['room']
    leave_room(room)
    print(f"User left room: {room}")

if __name__ == '__main__':
    socketio.run(app)
