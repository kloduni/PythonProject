class MedicalProduct:
    # constructor
    def __init__(self, item_id, name, price, quantity):
        self.item_id = item_id
        self.name = name
        self.price = price
        self.quantity = quantity

    # add more items to the stock
    def restock(self, amount):
        # only add if the amount is positive
        if amount > 0:
            self.quantity += amount
            return True
        return False

    # sell items
    def sell(self, amount):
        # check if we have enough items
        if amount > 0 and self.quantity >= amount:
            self.quantity -= amount
            return "Sold " + str(amount) + " items. Remaining: " + str(self.quantity)
        else:
            return "Error: not enough stock or invalid amount."
