from passenger_model import Ride
from typing import List
#sort list of rides based on Rating/ Price/ Time 

def TimeTuple(r: Ride) -> tuple:
    return(r.date,r.time) #fixed format of time to facilitate sorting

def sort(rides :List[Ride], sort_by :str)-> List[Ride]:
    if sort_by=="Rating":
        return sorted(rides, key=lambda r: -r.driver_rating) #higher rating first 
    if sort_by =="Time" :
        return sorted(rides, key= TimeTuple) # by earliest
    if sort_by=="Price":
        return sorted(rides, key=lambda r: r.price)# by cheapest
    return rides


