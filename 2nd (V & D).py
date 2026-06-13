#Accept the passenger's name from the user.
passengername = input("Type passenger name : ")

#Accept the base fare of the trip from the user and convert it to a float.
basefare = float(input("Type base fair of ride: "))

#Accept the distance of the trip (in kilometers or miles) as an integer.
distance = (int(input("Distance of the trip in km: ")))

#Calculate the subtotal by multiplying the base fare by the distance.
subtotal = basefare * distance

#Calculate the final total by adding a flat booking fee
final_total = subtotal+3.50
print(final_total)

#Create a boolean flag
status = bool(final_total > 50.00)
print(status)

#Print the final status string.
finalstatus = "Discount Approved" if status else "Standard Fare"
print(finalstatus)
