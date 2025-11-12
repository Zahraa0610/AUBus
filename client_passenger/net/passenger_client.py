#it's basically the bridge between gui and the server
import socket, json, threading 
from typing import Dict, Any, Optional
from . import passenger_protocols
from .event_bus import event_bus 

class PassengerClient: 
    def __init__(self, host: str="localhost", port: int= 5008):
        self.host=host
        self.port=port
        self.sock=Optional[socket.socket]= None
        self.listener_thread=Optional[threading.Thread]=None
        self.session:Optional[str] = None
    
    def connect(self):
        self.sock=socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        self.sock.connect((self.host,self.port))
        self.listener_thread = threading.Thread(target=self._listen_loop, daemon=True)
        self.listener_thread.start()
    
    def send(self, payload:Dict[str,Any])-> Dict[str,Any]:
        if self.session and "session" not in payload:
            payload["session"]=self.session
        text= json.dumps(payload) + "\n"
        self.sock.sendall(text.encode('utf-8'))
        data=self.sock.recv(8000).decode('utf-8')
        return json.loads(data)
    
    def _listen_loop(self):
        buffer=""
        while True:
            try: 
                chunk=self.sock.recv(8000).decode('utf-8')
                if not chunk: break
                buffer+= chunk
                while "\n" in buffer:
                    raw, buffer= buffer.split("\n", 1)
                    msg= json.loads(raw)
                    self._handle_message(msg)
            except Exception as e:
                print("Connection lost: ", e)
                break

    def _handle_message( self, msg: Dict[str: Any]):
        if "event" not in msg: return
        event=msg["event"]

        if event == passenger_protocols.Event.BOOKING_UPDATED:
            event_bus.booking_updated.emit(msg)
        elif event == passenger_protocols.Event.CHAT_MESSAGE:
            event_bus.chat_message.emit(msg)

    def search_rides(self, origin, destination, time_from, time_to, min_rating):
        request= passenger_protocols.make_search(origin, destination, time_from, time_to, min_rating)
        return self.send(request)
    
    def request_booking(self, ride_id, seats, solo, pay_by, email):
        request= passenger_protocols.make_request_booking(ride_id, seats, solo, pay_by, email)
        return self.send(request)
    
    def get_my_xp(self, email):
        request= passenger_protocols.make_get_xp(email)
        return self.send(request)
    
    def my_bookings(self, email):
        request= passenger_protocols.make_my_bookings(email)
        return self.send(request)
    
    def send_chat(self, thread_id, body):
        request = passenger_protocols.make_send_chat( thread_id, body)
        return self.send(request)
     
    def ping(self):
        return self.send(passenger_protocols.make_ping())
    
    def subscribe(self):
        return self.send(passenger_protocols.make_subscribe())

   