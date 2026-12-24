print("=======TRIP COST CALCULATOR=======")
distance = float(input("Enter distance covered(Km): "))
efficiency = float(input("Enter the fuel efficiency (km/ liter): "))
liter_price = float(input("Enter the price per liter: "))

if distance <= 0 or efficiency <= 0 or liter_price<=0:
    print("\nError: Please enter a positive value!")
else:
    
    fuel_required = distance/ efficiency

    total_trip = fuel_required * liter_price

    print("========TOTAL TRIP COST===========")
    print("Distance:", distance, "KM")
    print("Fuel Efficiency:", efficiency, "KM/L")
    print("Price per liter:", liter_price, "(Ugx)")
    print("Required fuel:", round(fuel_required, 2), "L")
    print("Total trip cost:", round(total_trip, 2), "(Ugx)")
    print("===================================")