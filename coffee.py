# We need to import Order so we can search through Order.all
from order import Order

class Coffee:
    def __init__(self, name):
        self.name = name

    def orders(self):
        # Returns a list of all orders for this coffee
        return [order for order in Order.all if order.coffee == self]

    def customers(self):
        # Returns a unique list of customers who ordered this coffee
        unique_customers = {order.customer for order in self.orders()}
        return list(unique_customers)

    def num_orders(self):
        return len(self.orders())

    def average_price(self):
        my_orders = self.orders()
        if len(my_orders) == 0:
            return 0
        
        total_price = sum([order.price for order in my_orders])
        return total_price / len(my_orders)