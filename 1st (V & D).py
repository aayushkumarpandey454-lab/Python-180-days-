
#Accept an item name from the user.
item = input("Write your item name here: ")

#Accept the price of the item from the user and convert it to a float
price = float(input("Right your price of item here: "))

#Accept the quantity of the item from the user and convert it to an integer.
quantity = int(input("Write your quantity of item here: "))

#Calculate the subtotal by multiplying the price and quantity.
subtotal = price*quantity

#Calculate a final total by adding a flat shipping fee of 5.50 to the subtotal.
print(subtotal+5.50)

#Create a boolean flag (True/False) by checking if the final total is strictly greater than 100.00.
criteria = subtotal + 5.50 > 100.00
print(bool(criteria))

#Use a single-line if/else statement (ternary operator) to assign a status string based on that boolean flag.
statement = ("no","yes")[criteria]
print(type(statement),statement)

#If the flag is True, the status must be "Elite". If it is False, the status must be "Standard".
loyalty = ("premium","elite")[criteria]
print(loyalty)












