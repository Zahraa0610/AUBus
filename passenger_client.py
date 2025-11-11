import socket # TCP sockets
import json # JSON encode/decode
from typing import Dict, Any # type hints


class NetworkClient:
    def __init__(self, host: str = "localhost", port: int = 5008):
        self.sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM) # create TCP socket
        self.sock.connect((socket.gethostbyname(host), port)) # connect to server


    def _send_recv(self, payload: Dict[str, Any], max_len: int = 8192) -> Dict[str, Any]:
        text = json.dumps(payload) # dict -> JSON text
        self.sock.send(text.encode("utf-8")) # send as bytes
        raw = self.sock.recv(max_len) # read reply bytes
        return json.loads(raw.decode("utf-8")) # try JSON parse

# ---- Passenger endpoints (match server 'Purpose' switches) ----
    def search_rides(self, *, origin: str, destination: str, date: str,
        time_from: str, time_to: str, min_rating: float) -> Dict[str, Any]:
            return self._send_recv({
                "Purpose": "Search rides", # server will branch on this
                "Origin": origin,
                "Destination": destination,
                "Date": date,
                "TimeFrom": time_from,
                "TimeTo": time_to,
                "MinRating": min_rating,
                })


    def request_booking(self, *, ride_id: str, passenger_email: str,
        requested_seats: int, solo: int, pay_by: str) -> Dict[str, Any]:
            return self._send_recv({"Purpose": "Request booking",
                "RideId": ride_id,
                "PassengerEmail": passenger_email,
                "RequestedSeats": requested_seats,
                "Solo": solo, # 0 or 1
                "PayBy": pay_by, # "Money" or "XP"
                })



    def get_my_xp(self, *, passenger_email: str) -> Dict[str, Any]:
        return self._send_recv({
            "Purpose": "Get my XP",
            "PassengerEmail": passenger_email,
            })  