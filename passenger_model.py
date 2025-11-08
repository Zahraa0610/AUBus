from typing import Any, Dict
from dataclasses import dataclass

class Ride:
    def __init__(self,
                 ride_id:str,
                 driver_email:str, 
                 driver_first_name: str,
                 origin: str,
                 destination: str,
                 date: str,
                 time: str,
                 total_seats: int,
                 seats_available: int,
                 price: float,
                 driver_rating: float,
                 ):
        self.ride_id=ride_id
        self.driver_email = driver_email
        self.driver_first_name=driver_first_name
        self.origin=origin
        self.destination=destination
        self.date=self.date
        self.time= time
        self.total_seats=total_seats
        self.seats_available=seats_available
        self.price=price
        self.driver_rating=driver_rating

    def ride_dict(d: Dict[str: Any])-> "Ride":
        return Ride(  #make sure that the exact same name matches with Json :)
            ride_id=d["RideId"],
            driver_email=d["DriverEmail"],
            driver_first_name=d["DriverFirstName"],
            origin=d["Origin"],
            distination=d["Destination"],
            date=d["Date"],
            time=d["Time"],
            total_seats=int(d["TotalSeats"]),
            seats_available=int(d["SeatsAvailable"]),
            price=float(d["Price"]),
            driver_rating=float(d.get("DriverRating", 0))
            )
class Booking :
    def __init__(self,
                 booking_id: str,
                 ride_id:str,
                 passenger_email:str,
                 status:str, #accepted or rejected options
                 requested_seats: int,
                 solo:int, #if i want to book the ride exclusively (no one else can book the car) (0/1)
                 paid_by_xp: int, # whether paid by xp or not (0/1)
                 xp: int,
                 money: float #in LBP nedaam l eemle l watanye 
                 ):
        self.booking_id=booking_id
        self.ride_id=ride_id
        self.passenger_email=passenger_email
        self.status=status
        self.requested_seats=requested_seats
        self.solo=solo
        self.paid_by_xp=paid_by_xp
        self.xp=xp
        self.money=money
    
    def booking_dict(d: Dict[str,Any])->"Booking":
        return Booking(
            booking_id=d["BookingId"],
            ride_id=d["RideID"],
            passenger_id=d["PassengerId"],
            status=d["Status"],
            requested_seats=int(d["RequestedSeats"]),
            solo=int(d["Solo"]),
            paid_by_xp=int(d["PaidByXP"]),
            xp=int(d["XP"]),
            money=float(d["Money"])
        )
    
class filterParameters:
    origin:str
    destination: str
    Date: str
    time: str
    rating: float
    sortby : str

