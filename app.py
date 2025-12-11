from flask import Flask
from flask_socketio import SocketIO, emit

app = Flask(__name__)
app.config['SECRET_KEY'] = 'segredo123'

socketio = SocketIO(app, cors_allowed_origins="*")


@socketio.on('mensagem')
def receber_mensagem(data):
    print("Mensagem recebida:", data)
    emit('mensagem', data, broadcast=True)

@socketio.on('connect')
def conectado():
    print("parceiro conectado")
    emit('mensagem', "o parceiro entrou no chat", broadcast=True)


@socketio.on('disconnect')
def desconectado():
    print("parceiro saiu")
    emit('mensagem', "o parceiro saiu do chat", broadcast=True)


if __name__ == "__main__":
    socketio.run(app, host="0.0.0.0", port=5000, debug=True)
