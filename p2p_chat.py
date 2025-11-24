# p2p_chat.py
import socket
import threading

# p2p_chat.py
import socket
import threading

class P2PChatNode:
    def __init__(self, listen_port, role="UNKNOWN"):
        self.listen_port = listen_port
        self.role = role              # <-- add this
        self.listener_sock = None
        self.conn = None  # socket connected to peer
        self._alive = False

        self.chat_window = None

    def start_listener(self):
        self.listener_sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.listener_sock.bind(("0.0.0.0", self.listen_port))
        self.listener_sock.listen()
        self._alive = True
        print(f"[{self.role}] Listening on port {self.listen_port}")
        threading.Thread(target=self._accept_loop, daemon=True).start()

    def _accept_loop(self):
        while self._alive:
            conn, addr = self.listener_sock.accept()
            print(f"[{self.role}] Accepted connection from {addr}")
            self.conn = conn
            threading.Thread(target=self._recv_loop, args=(conn,), daemon=True).start()

    def _recv_loop(self, conn):
        while self._alive:
            data = conn.recv(4096)
            if not data:
                break
            text = data.decode("utf-8")
            print(f"[{self.role}] P2P chat received:", text)

            if self.chat_window is not None:
                # emit via signal, as we discussed earlier
                try:
                    self.chat_window.message_received.emit(text)
                except Exception as e:
                    print(f"[{self.role}] Error emitting message_received signal:", e)

    def connect_to_peer(self, ip, port):
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((ip, port))
        self.conn = s
        print(f"[{self.role}] Connected to peer {ip}:{port}")
        threading.Thread(target=self._recv_loop, args=(s,), daemon=True).start()

    def send_message(self, text):
        if self.conn:
            print(f"[{self.role}] Sending:", text)
            self.conn.send(text.encode("utf-8"))
        else:
            print(f"[{self.role}] No conn yet; cannot send")
