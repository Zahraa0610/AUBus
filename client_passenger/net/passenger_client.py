# client_passenger/net/passenger_client.py
# Bridge between GUI and server (line-delimited JSON over TCP).

import socket, json
from typing import Dict, Any, Optional
from . import passenger_protocols as P



class PassengerClient:
    def __init__(self, host: str = "localhost", port: int = 5008):
        self.host = host
        self.port = port
        self.sock: Optional[socket.socket] = None


    # ---------------- connection ----------------

    def connect(self):
        if self.sock is not None:
            return 
        s= socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.connect((socket.gethostbyname(self.host), self.port))
        self.sock=s


    def close(self):
        if self.sock is not None:
            try:
                self.sock.close()
            finally:
                self.sock=None

    #---------------helper---------------
    def _send_recv(self, payload:Dict[str,Any], max_length:int=80000):

        assert self.sock is not None, "Socket not connected"
        text=json.dumps(payload)
        self.sock.sendall((text+"\n").encode("utf-8"))

        raw= self.sock.recv(max_length)
        if not raw: return{}
        try :
            return json.loads(raw.encode("utf-8"))
        except json.JSONDecodeError: return{}

    #--------------API---------------------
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
    ) -> bool:
        """
        Send the passenger's ride request form to the server.
        The server will forward it to matching drivers.
        We only care if it was accepted (ok=True), not about immediate results.
        """
        if direction == "From AUB":
            dir_key = "FromAUB"
        elif direction == "To AUB":
            dir_key = "ToAUB"
        else:
            dir_key = "Any"

        # Your SearchReq doesn't have passenger_email, but the server will need it.
        # Easiest: extend the payload with it (server should read it).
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
        payload["passenger_email"] = passenger_email

        reply = self._send_recv(payload)
        # For now we expect something like {"ok": true}
        return bool(reply.get("ok", False)) if reply else False

    def search_rides(
            self, 
            *,
            origin:str,
            destination: str,
            time_from: str, 
            time_to: str, 
            min_rating:float, 
            driver_first_name:str,
            date:str, 
            direction:str,
    ):
        if direction=="From AUB":
            dir_key="From AUB"
        elif direction=="To AUB":
            dir_key="To AUB"
        else:  
            dir_key="Any"

        payload= P.make_search(
            origin=origin,
            destination=destination,
            time_from=time_from,
            time_to=time_to,
            min_rating=min_rating,
            driver_first_name=driver_first_name,
            date=date,
            direction=dir_key,
        )
        reply=self._send_recv(payload)

        if not reply or not reply.get("ok", False):
            return[]
        
        results= reply.get("results", [])
        return results if isinstance(results, list) else []
    
    def request_booking(self, email: str):
        payload = P.make_my_bookings(email)
        reply = self._send_recv(payload)
        if not reply or not reply.get("ok", False):
            return []
        bookings= reply.get("bookings", list) 
        return bookings if isinstance(bookings, list) else []
    
    def get_xp(self, passenger_email: str) -> int:
        payload = P.make_get_xp(passenger_email)
        reply = self._send_recv(payload)
        if not reply or not reply.get("ok", False):
            return 0
        return int(reply.get("BalanceXP", 0))
    
    def send_chat(self, thread_id:str, body: str):
        payload= P.make_send_chat(thread_id, body)
        reply=self._send_recv(payload)
        return reply
            
    def complete_ride(self, booking_id:str):
        payload=P.make_complete_ride(booking_id)
        reply=self._send_recv(payload)
        return bool(reply.get("ok", False)) if reply else False
    
    def rate_driver(self, booking_id:str, stars: float):
        payload=P.make_rate_driver(booking_id, stars)
        reply= self._send_recv(payload)
        return bool(reply.get("ok", False)) if reply else False
