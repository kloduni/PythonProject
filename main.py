from models import MedicalProduct

def get_price(product):
    return product.price

def main():
    products = [
        MedicalProduct(1, "Aspirin", 5.99, 50),
        MedicalProduct(2, "Bandages", 2.50, 100),
        MedicalProduct(3, "Thermometer", 15.00, 3),
        MedicalProduct(4, "Cough Syrup", 8.75, 20)
    ]

    print("Checking if any low stock products")
    # check if items are running low
    for p in products:
        if p.quantity < 5:
            print("Warning: " + p.name + " has low stock")

    print("\nProducts sorted by price")

    products.sort(key=get_price)
    
    # print sorted items
    for p in products:
        print(p.name + " - " + str(p.price))

    print("\nTesting methods on " + products[2].name + ":")
    test_item = products[2]
    print("Initial quantity: " + str(test_item.quantity))
    
    # add 10 more
    test_item.restock(10)
    print("Quantity after restocking 10: " + str(test_item.quantity))

    # try to sell 5 items
    res1 = test_item.sell(5)
    print(res1)

    # try to sell too many items to test the error message
    res2 = test_item.sell(20)
    print(res2)


if __name__ == "__main__":
    main()
