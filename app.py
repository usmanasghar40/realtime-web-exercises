from chatapp import create_app, socketio

app = create_app()

socketio.run(app,host='https://chat-app-ai-5eed9d1495e8.herokuapp.com',port=5001)