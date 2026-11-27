#exercise 1
def calculate_tax(price, rate):
    return price * rate

print(f"Tax on $100 at 7%: ${calculate_tax(100, 0.07):.2f}")
print(f"Tax on $250 at 8%: ${calculate_tax(250, 0.08):.2f}")

#exercise 2
def apply_discount(price, tier):
    if tier == "gold":
        return price * (1 - 0.15)
    elif tier == "silver":
        return price * (1 - 0.10)
    elif tier == "bronze":
        return price * (1 - 0.05)
    else:
        return price

for tier in ["gold", "silver", "bronze", "none"]:
    print(f"{tier + ':':<8}${apply_discount(200, tier):.2f}")


#exercise 3
def final_price(price, tier, tax_rate):
    discounted = apply_discount(price, tier)
    return discounted + calculate_tax(discounted, tax_rate)

discounted = apply_discount(200, "gold")
with_tax = discounted + calculate_tax(discounted, 0.07)

print(f"After gold discount: ${discounted:.2f}")
print(f"After tax: ${with_tax:.2f}")
print(f'final_price(200, "gold", 0.07) = ${final_price(200, "gold", 0.07):.2f}')


#exercise 4

orders = [(200, "gold"), (150, "silver"), (80, "bronze"), (500, "none")]
for price, tier in orders:
    total = final_price(price, tier, 0.07)
    print(f"Price: ${price} | Tier: {tier} | Final: ${total:.2f}")





#exercise 5
#problem






#exercise 6

x = 100   # global variable

def double_it():
    x = 999   # local variable — different from global x!
    return x * 2

print(x)           # what prints here?  100
print(double_it()) # what prints here? 1998
print(x)           # has x changed? 100





