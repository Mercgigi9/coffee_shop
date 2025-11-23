from customer import Customer
from coffee import Coffee

# 1. Create Coffees
latte = Coffee("Latte")
espresso = Coffee("Espresso")

# 2. Create Customers
alice = Customer("Alice")
bob = Customer("Bob")

# 3. Create Orders
alice.create_order(latte, 5.0)
alice.create_order(latte, 6.0)
bob.create_order(espresso, 3.0)
bob.create_order(latte, 5.0)

# 4. Test results
print(f"Latte Orders: {latte.num_orders()}") 
print(f"Alice's Coffees: {[c.name for c in alice.coffees()]}")

top_fan = Customer.most_aficionado(latte)
print(f"Biggest Latte Fan: {top_fan.name}")