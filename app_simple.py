from flask import Flask, send_file
from flask_socketio import SocketIO, emit, join_room
import os

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins="*")

@app.route('/')
def index():
    return send_file('index.html')

# Simple in-memory storage
messages = {}
servers = {
    'server1': {'name': 'Gaming', 'channels': ['general', 'voice']},
    'server2': {'name': 'Study', 'channels': ['homework', 'voice']}
}

@socketio.on('join_room')
def handle_join(data):
    room = data['room']
    join_room(room)
    emit('user_joined', {'username': data['username']}, room=room)

@socketio.on('send_message')
def handle_message(data):
    room = data['room']
    if room not in messages:
        messages[room] = []
    messages[room].append(data)
    emit('new_message', data, room=room)

@socketio.on('voice_signal')
def handle_voice(data):
    emit('voice_signal', data, room=data['target'], skip_sid=True)

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5001))  # Changed to 5001
    socketio.run(app, host='0.0.0.0', port=port, debug=False)
