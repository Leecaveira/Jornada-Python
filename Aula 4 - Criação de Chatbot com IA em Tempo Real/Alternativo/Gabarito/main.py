# site com os scripts: https://cdnjs.com/
# bibliotecas a instalar: 
    # Flask – pip install flask
    # Socketio – pip install python-socketio / pip install flask-socketio
    # Simple Websocket – pip install simple-websocket

import os

from flask import Flask, render_template # estruturas para criar o site
from flask_socketio import SocketIO, send # estruturas para criar o chat

app = Flask(__name__) # cria o site

# chave de seguranca: NAO deixe fixa no codigo. Defina SECRET_KEY no ambiente.
# (o nome certo da config no Flask e SECRET_KEY, nao SECRET)
app.config["SECRET_KEY"] = os.getenv("SECRET_KEY", "dev-apenas-troque-isto")

# DEBUG so em desenvolvimento: FLASK_DEBUG=0 no ambiente desliga
app.config["DEBUG"] = os.getenv("FLASK_DEBUG", "1") == "1"

# sem cors_allowed_origins="*": por padrao so a mesma origem acessa o chat
socketio = SocketIO(app)

@socketio.on("message") # define que a função abaixo vai ser acionada quando o evento de "message" acontecer
def gerenciar_mensagens(mensagem):
    if not isinstance(mensagem, str) or not mensagem.strip():
        return # ignora mensagens vazias ou que nao sejam texto
    print(f"Mensagem: {mensagem}")
    send(mensagem, broadcast=True) # envia a mensagem para todo mundo conectado no site

@app.route("/") # cria a página do site
def home():
    return render_template("index.html") # essa página vai carregar esse arquivo html que está aqui

if __name__ == "__main__":
    # roda local: só o seu computador acessa
    socketio.run(app, host="127.0.0.1", debug=app.config["DEBUG"])
