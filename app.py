from flask import Flask, render_template
from flask_socketio import SocketIO
from monitor import DispositivoFactory
import time

app = Flask(__name__)

socketio = SocketIO(app, cors_allowed_origins="*", async_mode='threading')

ativos = [
    DispositivoFactory.criar_dispositivo("firewall", "FireWall"),
    DispositivoFactory.criar_dispositivo("servidor", "Core-Srv-01")
]

@app.route('/')
def index():
    return render_template('index.html')

def background_loop():
    """Loop que envia os dados para o index"""
    while True:
        status_atual = [d.analisar_status() for d in ativos]
        socketio.emit('update', status_atual) # Envia
        socketio.sleep(2) # Pausa segura

@socketio.on('connect')
def on_connect():
    print("Conexão estabelecida com sucesso!")
    # Inicia o loop assim que alguém entra no site
    socketio.start_background_task(background_loop)

if __name__ == '__main__':
    socketio.run(app, debug=True, port=5000)