from flask import Flask, render_template
from flask_socketio import SocketIO, emit

app = Flask(__name__)
app.config['SECRET_KEY'] = 'secret!'
socketio = SocketIO(app)


@app.route('/')
def index():
    return render_template('index.html')


@socketio.on('connect')
def handle_connect():
    print('Клиент подключился')


@socketio.on('disconnect')
def handle_disconnect():
    print('Клиент отключился')


@socketio.on('message')
def handle_message(data):
    # data — это JSON от клиента, например: {"text": "привет"}
    print('Получено сообщение:', data)
    # broadcast=True — разослать всем подключённым клиентам
    emit('message', data, broadcast=True)


if __name__ == '__main__':
    socketio.run(app, debug=True, allow_unsafe_werkzeug=True)