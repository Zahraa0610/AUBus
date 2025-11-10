# the purpose of this file is basically to unify the keywords i used to define methods (purposes) like request , getXP ...
# it's not a gui, socket nor db , it's just a contract to prevent typos, and to keep client and server in sync and easy to see 

from typing import Literal, List, Dict, Any, Optional,  TypedDict
#typedDict gives a hint on what type of variables to expect 

# purposes:
class Purpose: 
    SEARCH_FOR_RIDE= "SearchForRide"
    REQUEST_BOOKING= "RequestBooking"
    MY_BOOKINGS="MyBookings"
    GET_XP="GetXP"
    SEND_CHAT="SendChat"
    PING="Ping" # to check that the connection is not lost 

class Event:
    DRIVER_DECISION="DriverDecision" #returns if the driver accepted the request or not 
    CHAT_MESSAGE="ChatMessage" # a new chat message 
    BOOKING_UPDATED="BookingUpdated" # booking status changed 

#Request shape will look like this(json structure)

class req(TypedDict):
    Purpose: str

class search(req):
    Purpose: Literal["SearchForRide"] 
    origin: str
    destination: str
    early: str
    late: str

class RequestBookingReq(req):
    purpose: Literal["RequestBooking"]
    ride_id: str

class MybookingReq(req):
    purpose: Literal["MyBookings"]

class getXPReq(req):
    Purpose=Literal["GetXP"]

class SendChatReq(req):
    purpose: Literal["SendChat"]
    thread_id: str
    body: str

class PingReq(req):
    purpose: Literal["Ping"]
    emptyMsg: str  

# now the reply part

class RideID(TypedDict, total=False): #total=false means that by default that the dictionary might be empty (i guess)
    id: str
    driver_name: str
    origin: str
    destination: str
    depart_time: str      
    seats_left: int
    price: float 
    XP: int

class searchReply:
    ok:bool
    results: List[RideID] # all the rides that matches the user request

class MyBookingsReply:
    ok: bool
    bookings: List[RideID] #only the rides accepted (in history page)

class getXPReply:
    ok: bool
    xp: int

class SendChatReply: # not sure of this bas halyan ill leave it hek 
    ok: bool
    thread_id: str
    message_id: str

# now the events

class BookingUpdatedEvent(TypedDict):
    event: Literal["BookingUpdated"]
    booking_id: str
    status: Literal["pending", "accepted", "rejected", "cancelled"] #when passenger sends the request status= pending, when driver accepts status= accepted 
                                                                    # when driver reject status= rejected ,  when passenger cancels status= cancelled 


class ChatMessageEvent(TypedDict):
    event: Literal["ChatMessage"]
    thread_id: str
    from_email: str
    body: str
    sent_at: str 

class DriverDecisionEvent(TypedDict):
    event: Literal["DriverDecision"]
    booking_id: str
    decision: Literal["accepted", "rejected"]
    driver_email: str 

# will insert here how the json would look like 

def make_search(origin: str, destination: str, early: str, late: str) -> search:
    return {
        "purpose": Purpose.SEARCH_FOR_RIDE,
        "origin": origin,
        "destination": destination,
        "early": early,
        "late": late,
    }

def make_request_booking(ride_id: str) -> RequestBookingReq:
    return {
        "purpose": Purpose.REQUEST_BOOKING,
        "ride_id": ride_id,
    }

def make_my_bookings() -> MybookingReq:
    return {"purpose": Purpose.MY_BOOKINGS}

def make_get_xp() -> getXPReq:
    return {"purpose": Purpose.GET_XP}

def make_send_chat(thread_id: str, body: str) -> SendChatReq:
    return {
        "purpose": Purpose.SEND_CHAT,
        "thread_id": thread_id,
        "body": body,
    }

def make_ping(emptyMsg: str) -> PingReq:
    return {"purpose": Purpose.PING,
             "emptyMsg": emptyMsg}

 