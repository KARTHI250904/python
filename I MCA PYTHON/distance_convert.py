choice = input("Enter 1 for km->miles or 2 for miles->km: ")

if choice == '1':
    km = float(input("Enter kilometers: "))
    miles = km * 0.621371
    print(f"{km} km = {miles} miles")
else:
    miles = float(input("Enter miles: "))
    km = miles / 0.621371
    print(f"{miles} miles = {km} km")
