from typing import Any, Dict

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
            total_seats=d["TotalSeats"],
            seats_available=d["SeatsAvailable"],
            price=d["Price"],
            driver_rating=d["DriverRating"]
            )
        