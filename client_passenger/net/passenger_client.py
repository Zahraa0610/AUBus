import socket
import json
from typing import Dict, Any, List, Optional

from . import passenger_protocols as P


class PassengerClient:

    def __init__(self, host: str = "localhost", port: int = 5008) -> None:
        self.host = host
        self.port = port
        self.sock: Optional[socket.socket] = None

    # connection 
    def connect(self) -> None:
        """Open a TCP connection to the passenger server."""
        if self.sock is not None:
            return
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((socket.gethostbyname(self.host), self.port))
        self.sock = s

    def close(self) -> None:
        """Close the TCP connection."""
        if self.sock is not None:
            try:
                self.sock.close()
            finally:
                self.sock = None

    # helper

    def _send_recv(self, payload: Dict[str, Any], max_len: int = 65536) -> Dict[str, Any]:
        """
        Send one JSON object as a line, receive one JSON reply (also a line),
        and parse it as a dict.
        """
        assert self.sock is not None, "Socket not connected"

        text = json.dumps(payload)
        # newline-terminated JSON so the server can read line-by-line
        self.sock.sendall((text + "\n").encode("utf-8"))
        
        try:
            raw = self.sock.recv(max_len)
        except Exception as e:
            print("Recv error in _send_recv:", e)
            return {}

        if not raw:
            return {}

        try:
            return json.loads(raw.decode("utf-8"))
        except json.JSONDecodeError:
            return {}

    # API

    def send_ride_request(
        self,
        *,
        origin: str,
        destination: str,
        time_from: str,
        time_to: str,
        min_rating: float,
        driver_first_name: str,
        date: str,
        direction: str,
        passenger_email: str,
    ) : 
        # Map GUI direction text to protocol key
        if direction == "From AUB":
            dir_key = "FromAUB"
        elif direction == "To AUB":
            dir_key = "ToAUB"
        else:
            dir_key = "Any"

        # Build the base SearchReq payload
        payload = P.make_search(
            origin=origin,
            destination=destination,
            time_from=time_from,
            time_to=time_to,
            min_rating=min_rating,
            driver_first_name=driver_first_name,
            date=date,
            direction=dir_key,
        )

        # Extend with passenger email so the server knows who requested
        payload["passenger_email"] = passenger_email
        try:
            reply = self._send_recv(payload)
        except Exception as e:
            print("Something's happening...", e)
            reply = {}
        # Expect something like: {"ok": true}
        return bool(reply.get("ok", False)) if reply else False

    def my_bookings(self, email: str) -> List[Dict[str, Any]]:
        """
        Ask for all bookings related to this passenger.
        PassengerPage will filter to status == 'accepted'.
        """
        payload = P.make_my_bookings(email)
        # make sure server knows this is the passenger view
        payload["Sender"] = "Passenger"

        print("The payload is: ", payload)
        reply = self._send_recv(payload)

        if not reply or not reply.get("ok", False):
            return []

        bookings = reply.get("bookings", [])
        return bookings if isinstance(bookings, list) else []
        

    def request_booking(self, booking_id: str, passenger_email: str) -> Dict[str, Any]:
        """
        Confirm that the passenger chose THIS booking/driver.
        NOTE: the protocol currently calls this 'ride_id'; we put booking_id there,
        and you will handle that on the server side.
        """
        # Reuse the existing RequestBookingReq builder: it wants (ride_id, passenger_email)
        payload = P.make_request_booking(ride_id=booking_id, passenger_email=passenger_email)
        reply = self._send_recv(payload)
        # Expect: {"ok": bool, "BookingId": str} or similar
        return reply or {}

    def request_chat_info(self, driver_email: str) -> Optional[Dict[str, Any]]:
        """
        Ask the server for chat peer info (driver's IP).
        Expects the server to reply with a JSON object that has 'peer_ip'.
        """
        payload = {
            "Purpose": "ChatPeerInfo",
            "driver_email": driver_email,
        }

        reply = self._send_recv(payload)
        if not reply:
            print("request_chat_info: empty reply")
            return None

        if not reply.get("ok", False):
            print("request_chat_info: server error:", reply)
            return None

        if "peer_ip" not in reply:
            print("request_chat_info: 'peer_ip' not in reply:", reply)
            return None

        print("request_chat_info worked:", reply)
        return reply

    def rating(self, my_email, peer_email, selected):
        parts = selected.split()
        try:
            numeric_rating = float(parts[-1])
        except Exception:
            numeric_rating = 0.0

        payload = {
            "Purpose": "Rating",
            "Email": my_email,
            "Peer email": peer_email,
            "Rating": numeric_rating,
        }

        print("Sending rating payload:", payload)

        reply = self._send_recv(payload)
        print("Rating reply from server:", reply)
        return reply

