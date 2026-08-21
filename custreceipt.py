raw_delivery = [
    ("Apple", 0.75, 50),
    ("Banana", 0.40, 100),
    ("Milk", 2.50, 15),
    ("Bread", 1.80, 20),
    ("Apple", 0.75, 30),  # Extra stock of apples arriving
]

shopping_cart = ["Apple", "Apple", "Milk", "Dragonfruit", "Bread"]  #customr shopping cart

inventory = {}

for name,price,stock in raw_delivery:
    if name in inventory:
        inventory[name]["stock"] += stock
    else:
        inventory[name] = {                      #create inventory
            "price" : price,
            "stock" : stock
        }

def checkout(inventory, cart):
    receipt = []
    for item in inventory:
        if item not in inventory:
            print("Item is not available in store...")
        elif inventory[item] <= 0:
            print("Item is out of stock")
        else:
            inventory[item]["stock"] -= 1
            receipt.append({})
    
            
    

print(inventory)


