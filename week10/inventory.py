#Reflection
#1) The most surprising thing about lists was negative indexing. I didn't expect
# inventory[-1] to give me the last item without knowing how long the list was.

#2) In my calculus class i had to plug many x-values into a function and find the
# biggest and smallest results. In Excel i would copy formulas down a column but in
# Python I can put the values in one list and use max() and min().




#Exercise 1: Build the list
inventory = ["pen", "notebook", "stapler", "tape", "marker"]
print(inventory)
print(len(inventory))

#Exercise 2: Index Practice
print(inventory[0])
print(inventory[-1])
print(inventory[len(inventory) // 2])

#Exercise 3: Slicing
print(inventory[:3])
print(inventory[-2:])
print(inventory[::2])

#Exercise 4: Modify
inventory.append("envelope")
print(inventory)
inventory.remove("tape")
print(inventory)
inventory.sort()
print(inventory)

#Exercise 5: Tuple comparison
coords = (40.7128, -74.0060)
try:
    coords[0] = 99
except TypeError as e:
    print("TypeError caught:", e)
    print("Tuples are useful for coordinates because they can't be changed by accident.")
print(coords)

#Exercise 6: Average of a list of sales
sales = [100, 250, 75, 480, 200]
total = sum(sales)
count = len(sales)
print("Total:", total)
print("Count:", count)
print("Average:", total / count)
print("Best:", max(sales))
print("Worst:", min(sales))

#Exercise 7: Accumulator pattern
prices = [9.99, 14.99, 4.99, 24.99, 1.99]
discounted = []
for price in prices:
    discounted.append(round(price * 0.9, 2))
print(prices)
print(discounted)

#Exercise 8: Filters above threshold
sales = [340, 127, 589, 204, 467, 88, 731, 315, 62, 490]
high_sales = []
for s in sales:
    if s > 300:
        high_sales.append(s)
print(high_sales)
print("Count:", len(high_sales))
print("Avg:", round(sum(high_sales) / len(high_sales), 2))