from order import Order

class Customer:
    all = []

    def __init__(self, name):
        self.name = name
        Customer.all.append(self)

    def create_order(self, coffee, price):
        # Creates a new Order connecting this customer and the coffee
        new_order = Order(self, coffee, price)
        return new_order

    def orders(self):
        return [order for order in Order.all if order.customer == self]

    def coffees(self):
        unique_coffees = {order.coffee for order in self.orders()}
        return list(unique_coffees)

    @classmethod
    def most_aficionado(cls, coffee):
        highest_spender = None
        highest_amount = 0

        # Loop through every customer to see how much they spent on THIS coffee
        for customer in cls.all:
            total_spent = 0
            for order in customer.orders():
                if order.coffee == coffee:
                    total_spent += order.price
            
            if total_spent > highest_amount:
                highest_amount = total_spent
                highest_spender = customer
        
        return highest_spender
        
    
