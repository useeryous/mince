import webview
import threading
from server import start_server

def start_flask():
    app.run(host='127.0.0.1', port=5000, debug=False)


if __name__ == '__main__':
    flask_thread = threading.Thread(target=start_flask, daemon=True)
    flask_thread.start()

    webview.create_window('mince', 'http://127.0.0.1:5000')
    webview.start()
