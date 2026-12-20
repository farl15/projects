
groceries = []
prices = []
total = 0

while True:
    grocery = input(f"please enter your groceries (press q to quit) : ")
    if grocery.lower() =='q':
        break
    else:
        price = float(input(f"enter the price of the item : $"))
        groceries.append(grocery)
        prices.append(price)

print ("------- YOUR CART -------")

for grocery in groceries:
    print (grocery, end = " ")

print()

for price in prices:
    total += price

print(f"the total is ${total}")
