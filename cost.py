def hotelcost(nights):
    return 5000 *nights
def planeRideCost(city):
    if city =="london":
        return 40000
    elif city=="paris":
        return 30000
    elif city =="new delhi":
        return 7000
def totalcost(city,night,extramoney):
    return hotelcost(night)+planeRideCost(city)+extramoney

print("Plane ride cost for paris ",planeRideCost("Paris"))
print("Hotel cost for 7 nights will be around ",hotelcost(7))
print("Total cost for trip to paris for 7 nights will be ",totalcost("paris",7,10000))