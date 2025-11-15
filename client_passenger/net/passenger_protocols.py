# the purpose of this file is basically to unify the keywords i used to define methods (purposes) like request , getXP ...
# it's just a contract to prevent typos, and to keep client and server in sync and easy to see 

from typing import TypedDict, Literal, List
class Purpose:
    SEARCH_FOR_RIDE = "SearchForRide"
    REQUEST_BOOKING = "RequestBooking"
    MY_BOOKINGS = "MyBookings"
    GET_XP = "GetXP"
    SEND_CHAT = "SendChat"
    PING = "Ping"
    COMPLETE_RIDE="CompleteRide"
    RATE_DRIVER="RateDriver"

class Event:
    CHAT_MESSAGE = "ChatMessage"
    BOOKING_UPDATED = "BookingUpdated"
    XP_UPDATED= "XpUpdated"

#request method
class SearchReq(TypedDict):
    purpose : Literal["SearchForRide"]
    origin: str
    destination: str
    time_from:str
    time_to: str
    min_rating: str
    driver_first_name: str 
    date: str
    Direction: Literal["fromAUB", "toAUB"]

class RequestBookingReq(TypedDict):
    purpose: Literal["RequestBooking"]
    ride_id: str
    passenger_email: str

class MyBookingsReq(TypedDict):
    purpose:Literal["MyBookings"]
    email: str

class GetXPReq(TypedDict):
    purpose: Literal["GetXP"]
    passenger_email: str

class SendChatReq(TypedDict):
    purpose: Literal["SendChat"]
    thread_id: str
    body:str

class PingReq(TypedDict):
    purpose: Literal["Ping"]

class CompleteRideReq(TypedDict):
    purpose: Literal["CompleteRide"]
    booking_id: str

class RateDriverReq(TypedDict):
    purpose: Literal["RateDriver"]
    booking_id: str
    stars: float

#payloads

class Ride(TypedDict):
    ride_id: str
    driver_first_name: str
    driver_rating: float
    driver_completed_trips: int  # 0 if unknown
    origin: str
    destination: str
    date: str          # "YYYY-MM-DD"
    time: str
    notes: str #"" if none

class Booking(TypedDict):
    booking_id: str
    ride_id: str
    status: Literal["pending", "accepted", "rejected", "cancelled", "completed"]
    origin: str
    destination: str
    date: str
    time: str

#replies 
class SearchReply(TypedDict):
    ok: bool
    results: List[Ride]

class RequestBookingReply(TypedDict):
    ok: bool
    BookingId: str

class MyBookingsReply(TypedDict):
    ok: bool
    bookings: List[Booking]

class GetXPReply(TypedDict):
    ok: bool
    BalanceXP: int

class SendChatReply(TypedDict):
    ok: bool
    thread_id: str
    message_id: str

class CompleteRideReply(TypedDict):
    ok: bool

class RateDriverReply(TypedDict):
    ok: bool

#events 
class BookingUpdatedEvent(TypedDict):
    event: Literal["BookingUpdated"]
    booking_id: str
    status: Literal["pending", "accepted", "rejected", "cancelled", "completed"]
    thread_id: str

class ChatMessageEvent(TypedDict):
    event: Literal["ChatMessage"]
    thread_id: str
    from_email: str
    body: str
    sent_at: str

class XpUpdatedEvent(TypedDict):
    event: Literal["XpUpdated"]
    email: str
    balance: int

#builder 
def make_search(origin: str, destination: str, time_from: str, time_to: str,
                min_rating: float, driver_first_name: str,
                date: str, direction: str) -> SearchReq:
    return {
        "purpose": Purpose.SEARCH_FOR_RIDE,
        "origin": origin,
        "destination": destination,
        "time_from": time_from,
        "time_to": time_to,
        "min_rating": min_rating,
        "driver_first_name": driver_first_name,
        "date": date,
        "Direction": direction if direction in ("FromAUB", "ToAUB") else "Any",
    }

def make_request_booking(ride_id: str, passenger_email: str) -> RequestBookingReq:
    return {
        "Purpose": Purpose.REQUEST_BOOKING,
        "ride_id": ride_id,
        "passenger_email": passenger_email,
    }

def make_my_bookings(email: str) -> MyBookingsReq:
    return {"Purpose": Purpose.MY_BOOKINGS, "email": email}

def make_get_xp(passenger_email: str) -> GetXPReq:
    return {"Purpose": Purpose.GET_XP, "passenger_email": passenger_email}

def make_send_chat(thread_id: str, body: str) -> SendChatReq:
    return {"Purpose": Purpose.SEND_CHAT , "thread_id": thread_id, "body": body}

def make_ping() -> PingReq:
    return {"Purpose": Purpose.PING}

def make_complete_ride(booking_id: str) -> CompleteRideReq:
    return {"Purpose": Purpose.COMPLETE_RIDE, "booking_id": booking_id}

def make_rate_driver(booking_id: str, stars: int) -> RateDriverReq:
    return {"Purpose": Purpose.RATE_DRIVER, "booking_id": booking_id, "stars": stars}