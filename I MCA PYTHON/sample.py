trip={
    "UB001":{"trip_id":'UB001',"pickup":"Airport","drop":"chennai","fare":500},
    "UB002":{"trip_id":'UB002',"pickup":"Station","drop":"Bangalore","fare":700},
    "UB003":{"trip_id":'UB003',"pickup":"Mall","drop":"Hyderabad","fare":600}
    }

for trip_id,details in trip.items():
    print(trip_id)
    print(details["pickup"],"->",details["drop"])

