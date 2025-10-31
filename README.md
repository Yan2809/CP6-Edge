<h1 align="center">🌡️ Projeto IoT com ESP32 — Monitoramento Ambiental da Vinheria Agnello (FIWARE + MQTT)</h1>

## 📘 Descrição Geral
Este projeto implementa um sistema **IoT** com o **ESP32**, integrando os sensores **DHT22 (temperatura e umidade)** e **LDR (luminosidade)** para o monitoramento de ambientes em tempo real, além de um **LED controlado remotamente via MQTT**. 

O sistema é capaz de **publicar dados ambientais** e **receber comandos**, funcionando simultaneamente como **publisher** e **subscriber**.

Os dados são enviados via **protocolo MQTT**, no formato **JSON compatível com o padrão NGSIv2 do FIWARE**, permitindo integração com plataformas como o **Orion Context Broker** e **dashboards inteligentes**.

📍 **Cenário de Aplicação:** monitoramento ambiental da **adega da Vinheria Agnello**, onde temperatura, umidade e luminosidade influenciam diretamente a conservação dos vinhos.

---

## 🧠 Objetivos do Projeto

- Capturar e enviar dados de **temperatura, umidade e luminosidade**; 
- Enviar as informações via **MQTT** para um **servidor configurável (por IP)**;   
- Receber **comandos MQTT** para controle de um **LED remoto**;  
- Garantir compatibilidade com o **padrão NGSIv2 (FIWARE)**;  
- Enviar dados com **timestamp NTP (horário de Brasília)**;  
- Validar o envio e recebimento usando aplicativos como **MyMQTT**.
- **Visualizar os dados em um Dashboard Web** customizado para a Vinheria Agnello.

---

## 💻 Dashboard de Monitoramento em Tempo Real

Para facilitar a visualização dos dados ambientais da adega, foi desenvolvido um dashboard web que consome as mensagens MQTT publicadas pelo ESP32 e as exibe em tempo real.

### 🛠️ Tecnologias do Dashboard
| Componente | Tecnologia | Função |
|------------|------------|--------|
| **Backend**| **Python (Flask)** | Servidor web para hospedar o dashboard. |
| **Comunicação**| **paho-mqtt** | Cliente MQTT para se inscrever no tópico `/TEF/device001/attrs` e receber os dados do ESP32. |
| **Tempo Real**| **Flask-SocketIO** | Permite a comunicação bidirecional e em tempo real entre o backend (Python) e o frontend (navegador). |
| **Frontend** | **HTML, CSS (Bootstrap)** | Estrutura e layout customizado com tema de adega. |
| **Visualização**| **Chart.js** | Criação dos gráficos de histórico para Temperatura, Umidade e Luminosidade. |

### 📊 Funcionalidades
O dashboard exibe em tempo real:
1.  **Cards de Métricas Atuais:** Últimos valores de Temperatura (°C), Umidade Relativa (%), e Luminosidade (%).
2.  **Status do Dispositivo:** Indica se o servidor está conectado e recebendo dados.
3.  **Gráficos de Histórico:** Gráficos de linha que mostram a evolução das últimas 20 medições de Temperatura, Umidade e Luminosidade ao longo do tempo.

### ⚙️ Como Executar o Dashboard

1.  **Instalar Dependências:**
    ```bash
    pip3 install flask flask-socketio paho-mqtt
    ```
2.  **Estrutura de Arquivos:**
    Certifique-se de que os arquivos `app.py` e `index.html` (dentro da pasta `templates`) estejam na seguinte estrutura:
    ```
    📦 vinheria_agnello_dashboard
    ├── app.py                  # Lógica de backend (MQTT e SocketIO)
    └── 📁 templates
        └── index.html          # Frontend (Dashboard Web)
    ```
3.  **Iniciar o Servidor:**
    ```bash
    python3 app.py
    ```
    O servidor será iniciado na porta `5000`.
4.  **Acessar o Dashboard:**
    Abra seu navegador e acesse `http://localhost:5000`.

---

## 🧰 Ferramentas Utilizadas
| Categoria | Ferramenta / Tecnologia |
|------------|--------------------------|
| 🧱 **Hardware / Simulação** | ESP32 DevKit, Wokwi Simulator |
| 💻 **Desenvolvimento** | Arduino IDE, **Python (Flask)**, **JavaScript (Chart.js)** |
| ⚙️ **Comunicação** | MQTT, Broker Mosquitto, MyMQTT (Android) |
| 🧠 **Back-end IoT** | FIWARE (Orion Context Broker + IoT Agent MQTT + STH-Comet) |
| 🖥️ **Dashboard** | **Flask-SocketIO, paho-mqtt** |
| 🐳 **Containerização** | Docker e Docker Compose |
| 🔗 **APIs e Testes** | Postman |
| 📂 **Controle de Versão** | Git, Git Bash e GitHub |
| 💬 **Linguagem** | Arduino (C/C++), **Python** |

---

## ⚙️ Componentes Utilizados
| Componente | Quantidade | Função |
|-------------|-------------|--------|
| ESP32 DevKit | 1 | Microcontrolador principal |
| Sensor DHT22 | 1 | Mede temperatura e umidade |
| Sensor LDR | 1 | Mede intensidade luminosa |
| LED vermelho | 1 | Indica estado controlado via MQTT |
| Resistor 220Ω | 1 | Limita corrente do LED |
| Resistor 10kΩ | 1 | Pull-up do DHT22 |
| Protoboard + Jumpers | — | Montagem dos circuitos |

---

## 🔌 Esquema de Ligação

| Componente | Pino ESP32 | Observação |
|-------------|-------------|-------------|
| **DHT22 - VCC** | 3V3 | Alimentação |
| **DHT22 - DATA** | GPIO 15 | Comunicação digital |
| **DHT22 - GND** | GND | Terra |
| **LDR - VCC** | 3V3 | Alimentação |
| **LDR - GND** | GND | Terra |
| **LDR - OUT (analógico)** | GPIO 34 | Entrada analógica |
| **LED - Anodo (+)** | GPIO 2 | Saída digital, através do resistor |
| **LED - Catodo (-)** | GND | Terra |

🖼️ **Diagrama de Montagem:**  
<img src="./imagens/montagem.png" width="550">

---

## 🛰️ Fluxo de Dados IoT
```
[Sensores DHT22 + LDR] → [ESP32] → [Broker MQTT] → [Dashboard Web / Aplicação FIWARE / MyMQTT]
                         ↑
                   [Comando via MQTT para LED]
```

- O ESP32 coleta dados dos sensores e envia via **MQTT** a cada 4 segundos. 
- Os dados são estruturados em formato **JSON** e podem ser consumidos por qualquer sistema compatível com **MQTT** ou **FIWARE**. 
- Cada publicação inclui um **timestamp NTP** com horário de Brasília.
- O dispositivo também **ouve comandos** no tópico `/TEF/device001/cmd`, permitindo ligar ou desligar o LED remotamente.  

---

## 🧾 Estrutura dos Dados (JSON - NGSIv2)

```json
{
  "timestamp": "2025-10-20 21:15:00",
  "temperatura": 26.5,
  "umidade": 58.2,
  "luminosidade": 47.8
}
```

---

## 📡 Tópicos MQTT

| Tipo | Tópico | Descrição |
|------|--------|------------|
| **Publicação (Publisher)** | `/TEF/device001/attrs` | Publica dados ambientais em JSON |
| **Inscrição (Subscriber)** | `/TEF/device001/cmd` | Recebe comandos para o LED |
| **ID MQTT** | `fiware_001` | Identificador do dispositivo |

---

## 💡 Comandos Disponíveis via MQTT
O LED pode ser controlado enviando mensagens para o tópico `/TEF/device001/cmd`:

| Comando | Ação |
|:----------|:------|
| `device001@on\|` | Liga o LED |
| `device001@off\|` | Desliga o LED |

💬 **Exemplo (MyMQTT / MQTT Explorer):**
```
Tópico: /TEF/device001/cmd
Mensagem: device001@on|
```

---

## 🔔 Como se Inscrever e Testar no MQTT

Este guia assume que o seu ESP32 está conectado ao Broker.

### 🧩 Via Aplicativo **MyMQTT (Android)**:

1.  Conecte-se ao **Broker MQTT** (`test.mosquitto.org`, porta `1883`).
2.  **Para Monitorar os Dados (Sensores):**
    * Vá em **Subscribe** (Inscrever-se).
    * Adicione o tópico de Atributos: **`/TEF/device001/attrs`**
    * **Ação:** Você receberá a leitura JSON de `timestamp`, `temperatura`, `umidade` e `luminosidade` a cada 4 segundos na aba **Dashboard**.

3.  **Para Enviar Comandos (Controlar o LED):**
    * Vá em **Publish** (Publicar).
    * Use o tópico de Comando: **`/TEF/device001/cmd`**
    * No campo de *Message* (Mensagem), publique um dos comandos exatos:
        | Comando | Ação |
        |:----------|:------|
        | `device001@on\|` | Liga o LED |
        | `device001@off\|` | Desliga o LED |

---

## ⚙️ Configuração do Ambiente

### 🔧 Requisitos
- **Plataforma:** Arduino IDE, PlatformIO ou [Wokwi Simulator](https://wokwi.com/projects/445722602201940993)
- **Placa:** ESP32 Dev Module / ESP32 DevKit
- **Bibliotecas necessárias (ESP32):**

| #include no Código | Nome para Instalação no IDE |
|:---|:---|
| WiFi.h | N/A |
| time.h | N/A |
| DHT_U.h | N/A |
| PubSubClient.h | PubSubClient |
| Adafruit_Sensor.h | Adafruit Unified Sensor |
| DHT.h | DHT sensor library |

💡 **Dica:** O [Wokwi](https://wokwi.com/projects/445722602201940993) permite testar o projeto **de forma online**, simulando o ESP32, sensores e a conexão MQTT antes da execução em hardware físico.

---

### 🌐 Configurações Editáveis

Essas configurações permitem adaptar o projeto para **qualquer rede Wi-Fi ou broker MQTT**, bastando alterar os valores conforme o ambiente de uso.

```cpp
// === CONFIGURAÇÕES EDITÁVEIS ===
const char* SSID = "Wokwi-GUEST";           // Rede Wi-Fi (2.4GHz)
const char* PASSWORD = "";                  // Senha da rede
const char* BROKER_MQTT = "test.mosquitto.org";  // IP do Broker MQTT (substitua pelo seu)
const int BROKER_PORT = 1883;               // Porta do Broker MQTT
```

🔸 **Importante:**  
- Substitua `"test.mosquitto.org"` pelo **IP do seu servidor MQTT** quando estiver em produção.  
- Durante testes, você pode usar o broker público `test.mosquitto.org`.  
- É possível também mudar o **SSID** e **PASSWORD** para conectar em outras redes Wi-Fi, conforme a necessidade do ambiente de teste ou execução.

---

## 🧪 Testes e Validação
✅ **Leituras corretas** de temperatura, umidade e luminosidade.  
✅ **Timestamp NTP** sincronizado com horário de Brasília (GMT-3).  
✅ **Publicação e assinatura MQTT** totalmente funcionais.  
✅ **LED controlável remotamente** com feedback no console serial.  
✅ **Dashboard Web** customizado para visualização em tempo real.

Exemplo de saída serial:
```
📩 Mensagem recebida: device001@on|
💡 LED LIGADO e status publicado!
📡 Dados publicados no Broker MQTT:
{"timestamp":"2025-10-24 19:33:12","temperatura":25.8,"umidade":59.2,"luminosidade":42.3}
```

🖼️ *Exemplo de publicação via MQTT:*  
<img src="./imagens/mqtt_teste.jpg" width="250">

---

## 🧰 Estrutura do Projeto

```
📦 CP5-Edge
├── 📁 imagens
│   ├── montagem.png          # Esquemático do circuito
│   ├── mqtt_teste.jpg        # Evidência de comunicação MQTT
├── 📁 src
│   ├── main.ino              # Código principal do ESP32
├── 📁 vinheria_agnello_dashboard
│   ├── app.py                # Backend do Dashboard (Python/Flask)
│   └── 📁 templates
│       └── index.html        # Frontend do Dashboard (HTML/JS/Chart.js)
├── README.md                 # Documento explicativo e replicável
```

---

## 🧱 Integração com FIWARE (Orion Context Broker, STH-Comet e IoT Agent MQTT)
O projeto pode ser integrado ao **FIWARE** utilizando o **Orion Context Broker** para armazenar e gerenciar os dados enviados via MQTT.  
Essa configuração inclui a criação de uma **máquina virtual (VM)**, execução de containers via **Docker Compose** e testes no **Postman**.

📺 **Assista ao vídeo tutorial completo com o passo a passo:**  
👉 [Tutorial FIWARE + Docker + Postman (YouTube)](https://youtu.be/aT_5PpQ0mRk?si=AMZZoOOsoBCV9-i2)

---

## 🚀 Próximos Passos
- Criar **dashboards** personalizados com os dados do FIWARE;  
- Implementar **alertas automáticos** (ex.: temperatura > 25°C ou baixa luminosidade);  
- Adicionar **atuadores inteligentes**, como ventiladores e iluminação automatizada.

---

## 👨‍💻 Autores
**Yan Barutti — 566412**  
**Samuel Monteiro — 564391**  
**Leonardo Silva — 564929**  
**Guilherme Araújo — 561848**  
**Lucas Toledo — 563271**  

FIAP — Engenharia de Software  
📅 *Check Point 5 — Edge Computing (2025)*
