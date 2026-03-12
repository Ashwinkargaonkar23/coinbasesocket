import json
import websocket

SOCKET_URL = "wss://advanced-trade-ws.coinbase.com"

def on_open(ws):
    print("Connected to Coinbase WebSocket")

    subscribe_message = {
        "type": "subscribe",
        "product_ids": ["BTC-USD"],
        "channel": "ticker"
    }

    ws.send(json.dumps(subscribe_message))
    print("Subscribed to BTC-USD ticker")

def on_message(ws, message):
    print("Received message:")
    print(message)

def on_error(ws, error):
    print("Error:", error)

def on_close(ws, close_status_code, close_msg):
    print("Connection closed")

ws = websocket.WebSocketApp(
    SOCKET_URL,
    on_open=on_open,
    on_message=on_message,
    on_error=on_error,
    on_close=on_close
)

ws.run_forever()
