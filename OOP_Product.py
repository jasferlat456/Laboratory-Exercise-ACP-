class Product:
    inventory = []
    product_counter = 0

    def __init__(self, product_id, name, category, quantity, price, supplier):
      # set up a product in the inventory with all details needed
        self.product_id = product_id
        self.name = name
        self.category = category
        self.quantity = int(quantity)
        self.price = float(price)
        self.supplier = supplier

    @classmethod
    def add_product(cls, name, category, quantity, price, supplier):
      # make a new product and drop it directly into the inventory
        cls.product_counter += 1
        new_product = cls(cls.product_counter, name, category, quantity, price, supplier)
        cls.inventory.append(new_product)
        return "Product added successfully"

    @classmethod
    def update_product(cls, product_id, quantity=None, price=None, supplier=None):
      # find a selected product by id and change info
        for product in cls.inventory:
            if product.product_id == product_id:
                if quantity is not None:
                    product.quantity = quantity
                if price is not None:
                    product.price = price
                if supplier is not None:
                    product.supplier = supplier
                return "Product information updated successfully"
        return "Product not found"

    @classmethod
    def delete_product(cls, product_id):
      # remove the selected your product and check if its available
        for product in cls.inventory:
            if product.product_id == product_id:
                cls.inventory.remove(product)
                return "Product deleted successfully"
        return "Product not found"

    @classmethod
    def display_inventory(cls):
      # Print all the product inside the inventory
        if not cls.inventory:
            print("No product in inventory")
        else:
            for product in cls.inventory:
                print(
                    f"ID: {product.product_id} | "
                    f"Name: {product.name} | "
                    f"Category: {product.category} | "
                    f"Quantity: {product.quantity} | "
                    f"Price: {product.price} | "
                    f"Supplier: {product.supplier}"
                )


class Order:
    def __init__(self, order_id, product_id, quantity, customer_info=None):
        self.order_id = order_id
        self.product_id = product_id
        self.quantity = quantity
        self.customer_info = customer_info

    def place_order(self):
        for product in Product.inventory:
            if product.product_id == self.product_id:
                if product.quantity >= self.quantity:
                    product.quantity -= self.quantity
                    return f"Order placed successfully. Order ID: {self.order_id}"
                else:
                    return "Not enough quantity available"
        return "Product not found"
      
      #Displays the operation already did in the code
      
print("Basic Inventory Management")
print("Added to Inventory")
p1 = Product.add_product("Phone", "Electronics", 5, 3000, "Supplier C")
print(p1)
p2 = Product.add_product("Sofa", "Furniture", 20, 3000, "Supplier A")
print(p2)
Product.display_inventory()

print()
print("Updated Inventory")
p3 = Product.update_product(1, quantity=6, price=2500)
print(p3)
Product.display_inventory()

print()
p4 = Product.delete_product(2)
print(p4)
print("Deleted Inventory")
Product.display_inventory()

print()
order1 = Order(order_id=1, product_id=1, quantity=2, customer_info="Jasfer")
print(order1.place_order())

print()
print("Final Inventory")
Product.display_inventory()
