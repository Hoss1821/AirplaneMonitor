# Program that interfaces with FlightRadar API to get Plane Info

from FlightRadar24 import FlightRadar24API
api = FlightRadar24API()

flights = api.get_flights(...)
