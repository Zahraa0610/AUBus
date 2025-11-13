# client_passenger/net/passenger_client.py
# Bridge between GUI and server (line-delimited JSON over TCP).

import socket, json, threading
from typing import Dict, Any, Optional
from . import passenger_protocols as P
from .event_bus import event_bus


class PassengerClient:
    def __init__(self, host: str = "localhost", port: int = 5008):
        self.host = host
        self.port = port
        self.sock: Optional[socket.socket] = None
        self._alive: bool = False

        # Reader thread + buffer
        self._listener: Optional[threading.Thread] = None
        self._buf: str = ""

        # Simple request/response sync (one at a time)
        self._send_lock = threading.Lock()
        self._reply_ready = threading.Event()
        self._pending_reply: Optional[Dict[str, Any]] = None

    # ---------------- connection ----------------

    def connect(self) -> None:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((self.host, self.port))
        # (optional) faster small messages:
        try: s.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
        except OSError: pass

        self.sock = s
        self._alive = True

        self._listener = threading.Thread(target=self._listen_loop, daemon=True)
        self._listener.start()

    def close(self) -> None:
        self._alive = False
        if self.sock is not None:
            try:
                self.sock.shutdown(socket.SHUT_RDWR)
            except OSError:
                pass
            self.sock.close()
            self.sock = None

    # ---------------- low-level I/O ----------------

    def _send_line(self, text: str) -> None:
        assert self.sock is not None, "Socket not connected"
        self.sock.sendall(text.encode("utf-8"))

    def _listen_loop(self) -> None:
        if self.sock is None:
            return
        s = self.sock
        while self._alive:
            try:
                data = s.recv(65536)
            except OSError as e:
                event_bus.connection_lost.emit(str(e))
                break

            if not data:
                event_bus.connection_lost.emit("socket closed")
                break

            self._buf += data.decode("utf-8", errors="replace")
            while "\n" in self._buf:
                line, self._buf = self._buf.split("\n", 1)
                line = line.strip()
                if not line:
                    continue

                msg: Optional[Dict[str, Any]]
                try:
                    msg = json.loads(line)
                except json.JSONDecodeError:
                    continue  # skip malformed line

                # If it's an event → broadcast
                if isinstance(msg, dict) and "event" in msg:
                    ev = msg["event"]
                    if ev == P.Event.BOOKING_UPDATED:
                        event_bus.booking_updated.emit(msg)
                    elif ev == P.Event.CHAT_MESSAGE:
                        event_bus.chat_message.emit(msg)
                    elif ev == P.Event.XP_UPDATED:
                        # expect: {event:"XpUpdated", balance:int}
                        bal = msg.get("balance")
                        if isinstance(bal, (int, float)):
                            event_bus.xp_updated.emit(int(bal))
                    continue

                # Otherwise it is a reply to the most recent send()
                self._pending_reply = msg
                self._reply_ready.set()

        self._alive = False

    # ---------------- request/response ----------------

    def send(self, payload: Dict[str, Any], timeout: float = 15.0) -> Dict[str, Any]:
        if not self._alive or self.sock is None:
            raise RuntimeError("PassengerClient is not connected")

        line = json.dumps(payload, separators=(",", ":")) + "\n"

        with self._send_lock:
            # prepare to receive a new reply
            self._pending_reply = None
            self._reply_ready.clear()

            # send the request
            self._send_line(line)

            # wait for the reader to set the reply
            ok = self._reply_ready.wait(timeout=timeout)
            if not ok or self._pending_reply is None:
                raise TimeoutError("No reply received from server")

            return self._pending_reply

    # ---------------- high-level API ----------------

    def search_rides(
        self,
        origin: str,
        destination: str,
        time_from: str,
        time_to: str,
        min_rating: float,
        driver_first_name: str,
        date: str,
        direction: str,  # "FromAUB" or "ToAUB"
    ) -> Dict[str, Any]:
        req = P.make_search(
            origin, destination, time_from, time_to,
            min_rating, driver_first_name, date, direction
        )
        return self.send(req)

    def request_booking(self, ride_id: str, passenger_email: str) -> Dict[str, Any]:
        req = P.make_request_booking(ride_id, passenger_email)
        return self.send(req)

    def my_bookings(self, email: str) -> Dict[str, Any]:
        return self.send(P.make_my_bookings(email))

    def get_my_xp(self, email: str) -> Dict[str, Any]:
        return self.send(P.make_get_xp(email))

    def send_chat(self, thread_id: str, body: str) -> Dict[str, Any]:
        return self.send(P.make_send_chat(thread_id, body))

    def ping(self) -> Dict[str, Any]:
        return self.send(P.make_ping())

    # post-ride
    def complete_ride(self, booking_id: str) -> Dict[str, Any]:
        return self.send(P.make_complete_ride(booking_id))

    def rate_driver(self, booking_id: str, stars: int) -> Dict[str, Any]:
        return self.send(P.make_rate_driver(booking_id, stars))
