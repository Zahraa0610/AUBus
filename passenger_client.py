import json
import socket
from typing import List, Dict , Any
from passenger_model import Ride, Booking, filterParameters

class Passenger_api:
    def __init__(self, client_socket : socket.socket , email : str):
        self.client=client_socket
        self.email=email
    
    def send_and_receive(self, payload: Dict[str,Any])->Dict[str, Any]:
        msg = json.dumps(payload)
        self.client.send(msg.encode('utf-8'))
        msg2= self.client.recv(10000)
        return json.load(msg2.decode('utf-8'))
    
    def search_for_ride(self, param: filterParameters)->List[Ride]:
        request={
            "purpose": "Search for a ride",
            "Origin": param.origin,
            "Destination" :param.destination,
            "Time": param.time,
            "Rating": param.rating
        }
        reply=self.send_and_receive(request)
        rides = []
        for r in reply.get("Rides", []):
            ride_obj = Ride.from_dict(r)
            rides.append(ride_obj)
        return rides
    def List_All
