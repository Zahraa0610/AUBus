# the purpose of this file is basically to unify the keywords i used to define methods (purposes) like request , getXP ...
# it's just a contract to prevent typos, and to keep client and server in sync and easy to see 

from typing import TypedDict, Literal, List, NotRequired
class Purpose:
    SEARCH_FOR_RIDE = "SearchForRide"
    REQUEST_BOOKING = "RequestBooking"
    MY_BOOKINGS = "MyBookings"
    GET_XP = "GetXP"
    SEND_CHAT = "SendChat"
    PING = "Ping"
    SUBSCRIBE = "Subscribe"

class Event:
    CHAT_MESSAGE = "ChatMessage"
    BOOKING_UPDATED = "BookingUpdated"


class SearchReq(TypedDict):
    purpose: Literal["SearchForRide"]
    session: NotRequired[str]
    origin: str
    destination: str
    time_from: str   # "HH:MM"
    time_to: str 
    min_rating: NotRequired[float]

class RequestBookingReq(TypedDict):
    purpose: Literal["RequestBooking"]
    session: NotRequired[str]
    ride_id: str
    requested_seats: int
    solo: Literal[0, 1]
    pay_by: Literal["Money", "XP"]
    passenger_email: str

class MyBookingsReq(TypedDict):
    purpose: Literal["MyBookings"]
    session: NotRequired[str]
    email: str

class GetXPReq(TypedDict):
    purpose: Literal["GetXP"]
    session: NotRequired[str]
    passenger_email: str

class SendChatReq(TypedDict):
    purpose: Literal["SendChat"]
    session: NotRequired[str]
    thread_id: str
    body: str

class PingReq(TypedDict):
    purpose: Literal["Ping"]
    session: NotRequired[str]

class SubscribeReq(TypedDict):
    purpose: Literal["Subscribe"]
    session: NotRequired[str]

# ---------- Payload shapes ----------
class Ride(TypedDict):
    ride_id: str
    driver_first_name: str
    driver_rating: float
    driver_completed_trips: NotRequired[int]
    origin: str
    destination: str
    date: str          # "YYYY-MM-DD"
    time: str          # "HH:MM"
    seats_total: int
    seats_available: int
    price: float
    XP: int
    notes: NotRequired[str]

class Booking(TypedDict):
    booking_id: str
    ride_id: str
    status: Literal["pending", "accepted", "rejected", "cancelled"]
    origin: str
    destination: str
    date: str
    time: str
    seats: int
    pay_by: Literal["Money", "XP"]

# ---------- Replies ----------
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

# ---------- Events ----------
class BookingUpdatedEvent(TypedDict):
    event: Literal["BookingUpdated"]
    booking_id: str
    status: Literal["pending", "accepted", "rejected", "cancelled"]
    seats_available: NotRequired[int]
    thread_id: NotRequired[str]  # provided when accepted to unlock chat

class ChatMessageEvent(TypedDict):
    event: Literal["ChatMessage"]
    thread_id: str
    from_email: str
    body: str
    sent_at: str

# ---------- Helpers ----------
def make_search(origin: str, destination: str, time_from: str, time_to: str, min_rating: float = 0.0) -> SearchReq:
    return {
        "purpose": Purpose.SEARCH_FOR_RIDE,
        "origin": origin,
        "destination": destination,
        "time_from": time_from,
        "time_to": time_to,
        "min_rating": min_rating,
    }

def make_request_booking(ride_id: str, seats: int, solo: int, pay_by: str, passenger_email: str) -> RequestBookingReq:
    return {
        "purpose": Purpose.REQUEST_BOOKING,
        "ride_id": ride_id,
        "requested_seats": seats,
        "solo": solo,
        "pay_by": pay_by,  # "Money" or "XP"
        "passenger_email": passenger_email,
    }

def make_my_bookings(email: str) -> MyBookingsReq:
    return {"purpose": Purpose.MY_BOOKINGS, "email": email}

def make_get_xp(passenger_email: str) -> GetXPReq:
    return {"purpose": Purpose.GET_XP, "passenger_email": passenger_email}

def make_send_chat(thread_id: str, body: str) -> SendChatReq:
    return {"purpose": Purpose.SEND_CHAT, "thread_id": thread_id, "body": body}

def make_ping() -> PingReq:
    return {"purpose": Purpose.PING}

def make_subscribe() -> SubscribeReq:
    return {"purpose": Purpose.SUBSCRIBE}
