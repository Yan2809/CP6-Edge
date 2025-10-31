from flask import Flask, render_template
from flask_socketio import SocketIO
import paho.mqtt.client as mqtt
import json
import threading
import time

# ==== CONFIGURAÇÕES MQTT (Baseado no main.ino) ====
MQTT_BROKER = "test.mosquitto.org"
MQTT_PORT = 1883
MQTT_TOPIC = "/TEF/device001/attrs"
MQTT_KEEPALIVE = 60

# ==== CONFIGURAÇÕES FLASK / SOCKETIO ====
app = Flask(__name__)
# Usamos 'gevent' para compatibilidade com paho-mqtt e SocketIO
socketio = SocketIO(app, async_mode="threading", cors_allowed_origins="*")

# Variável global para armazenar o último dado recebido
ultimo_dado = {
    "timestamp": "N/A",
    "temperatura": "N/A",
    "umidade": "N/A",
    "luminosidade": "N/A"
}

# ---- Callbacks MQTT ----
def on_connect(client, userdata, flags, rc):
    """Callback chamado quando o cliente MQTT se conecta."""
    print(f"[MQTT] Conectado ao broker. Código de retorno: {rc}")
    client.subscribe(MQTT_TOPIC)
    print(f"[MQTT] Inscrito no tópico: {MQTT_TOPIC}")

def on_message(client, userdata, msg):
    """Callback chamado quando uma mensagem é recebida no tópico inscrito."""
    global ultimo_dado
    try:
        # O payload do ESP32 é uma string JSON
        payload_str = msg.payload.decode("utf-8")
        data = json.loads(payload_str)

        # Validação básica dos campos esperados
        if all(key in data for key in ["timestamp", "temperatura", "umidade", "luminosidade"]):
            ultimo_dado = data
            print(f"[MQTT] Novo dado recebido: {ultimo_dado}")

            # Envia o dado para todos os clientes web conectados via SocketIO
            socketio.emit("novo_dado", ultimo_dado)
        else:
            print(f"[MQTT] Payload JSON inválido ou incompleto: {data}")

    except json.JSONDecodeError:
        print(f"[MQTT] Erro ao decodificar JSON: {msg.payload}")
    except Exception as e:
        print(f"[MQTT] Erro ao processar mensagem: {e}")

# ---- Configuração do Cliente MQTT ----
client = mqtt.Client(mqtt.CallbackAPIVersion.VERSION1)
client.on_connect = on_connect
client.on_message = on_message

def mqtt_loop_start():
    """Função para iniciar o loop de rede do MQTT em uma thread separada."""
    while True:
        try:
            print(f"[MQTT] Tentando conectar a {MQTT_BROKER}:{MQTT_PORT}...")
            client.connect(MQTT_BROKER, MQTT_PORT, MQTT_KEEPALIVE)
            client.loop_forever() # Bloqueia, reconecta automaticamente
        except Exception as e:
            print(f"[MQTT] Erro de conexão: {e}. Tentando novamente em 5s...")
            time.sleep(5)

# Inicia o loop do MQTT em uma thread separada
mqtt_thread = threading.Thread(target=mqtt_loop_start)
mqtt_thread.daemon = True # Garante que a thread será encerrada com o programa principal
mqtt_thread.start()


# ---- Rota da Página Web ----
@app.route("/")
def index():
    """Renderiza a página principal do dashboard."""
    # O frontend será um arquivo HTML separado (index.html)
    return render_template("index.html")

# ---- Início do Servidor ----
if __name__ == "__main__":
    # O SocketIO com threading é executado diretamente pelo socketio.run
    # Não é necessário usar `host='0.0.0.0'` no ambiente do sandbox, mas é boa prática.
    print("[FLASK] Iniciando servidor web com SocketIO...")
    socketio.run(app, host='0.0.0.0', port=5000, debug=False)
