# p2p_chat.py
import socket
import threading

class P2PChatNode:
    def __init__(self, listen_port):
        self.listen_port = listen_port
        self.listener_sock = None
        self.conn = None  # socket connected to peer
        self._alive = False

        # 🔹 this will be set by the chatWindow
        self.chat_window = None

    def start_listener(self):
        self.listener_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.listener_sock.bind(("0.0.0.0", self.listen_port))
        self.listener_sock.listen()
        self._alive = True
        threading.Thread(target=self._accept_loop, daemon=True).start()

    def _accept_loop(self):
        while self._alive:
            conn, addr = self.listener_sock.accept()
            self.conn = conn
            threading.Thread(target=self._recv_loop, args=(conn,), daemon=True).start()

    def _recv_loop(self, conn):
        while self._alive:
            data = conn.recv(4096)
            if not data:
                break
            text = data.decode("utf-8")
            print("P2P chat received:", text)

            # 🔹 deliver to GUI
            if self.chat_window is not None:
                # ideally via Qt signals, but direct call is fine for now
                self.chat_window.on_message_receive(text)

    def connect_to_peer(self, ip, port):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((ip, port))
        self.conn = s
        threading.Thread(target=self._recv_loop, args=(s,), daemon=True).start()

    def send_message(self, text):
        if self.conn:
            self.conn.send(text.encode("utf-8"))
