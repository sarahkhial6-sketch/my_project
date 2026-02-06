class Product:
    def __init__(self, id, name, price, stock):
        self.id = id
        self.name = name
        self.price = price
        self.stock = stock

    def __str__(self):
        return f"ID: {self.id} | {self.name.ljust(15)} | Price: ${self.price:>7.2f} | Stock: {self.stock}"

class ShoppingCart:
    def __init__(self):
        self.items = {}

    def add_item(self, product, quantity):
        if product.stock >= quantity:
            self.items[product.id] = self.items.get(product.id, 0) + quantity
            product.stock -= quantity
            print(f"Added {quantity} x {product.name} to cart.")
        else:
            print(f"Sorry, only {product.stock} units available.")

    def calculate_total(self, products_dict):
        total = 0
        for p_id, qty in self.items.items():
            total += products_dict[p_id].price * qty
        return total

class ShoppingSystem:
    def __init__(self):
        self.products = {
            101: Product(101, "Laptop", 999.99, 5),
            102: Product(102, "Mouse", 25.50, 20),
            103: Product(103, "Keyboard", 45.00, 10),
            104: Product(104, "Monitor", 150.00, 7)
        }
        self.cart = ShoppingCart()
        # Admin credentials
        self.admin_pass = "admin123"

    def show_menu(self):
        print("\n--- ONLINE SHOPPING SYSTEM ---")
        print("1. View Products")
        print("2. Add to Cart")
        print("3. View Cart & Checkout")
        print("4. Exit")
        print("5. Admin: View Final Stock") # Added Admin Option

    def admin_panel(self):
        attempt = input("Enter Admin Password: ")
        if attempt == self.admin_pass:
            print("\n" + "="*30)
            print("   ADMIN STOCK AUDIT REPORT")
            print("="*30)
            print(f"{'Item Name':<15} | {'Remaining Stock':<15}")
            print("-" * 32)
            for p in self.products.values():
                # This displays the stock status after any transactions
                status = "LOW" if p.stock < 2 else "OK"
                print(f"{p.name:<15} | {p.stock:<15} [{status}]")
            print("="*30)
        else:
            print("Access Denied: Incorrect Password.")

    def run(self):
        while True:
            self.show_menu()
            choice = input("Select an option: ")

            if choice == '1':
                print("\nAvailable Products:")
                for p in self.products.values():
                    print(p)

            elif choice == '2':
                try:
                    p_id = int(input("Enter Product ID: "))
                    qty = int(input("Enter Quantity: "))
                    if p_id in self.products:
                        self.cart.add_item(self.products[p_id], qty)
                    else:
                        print("Invalid Product ID.")
                except ValueError:
                    print("Please enter numeric values.")

            elif choice == '3':
                if not self.cart.items:
                    print("Your cart is empty!")
                    continue
                
                print("\n--- Your Receipt ---")
                for p_id, qty in self.cart.items.items():
                    p = self.products[p_id]
                    print(f"{p.name} x {qty}: ${p.price * qty:.2f}")
                
                total = self.cart.calculate_total(self.products)
                print(f"TOTAL: ${total:.2f}")
                
                confirm = input("\nProceed to checkout? (y/n): ")
                if confirm.lower() == 'y':
                    print("Payment successful! Stock has been updated.")
                    self.cart = ShoppingCart() 
                
            elif choice == '4':
                print("Sayonara!")
                break
            
            elif choice == '5':
                self.admin_panel()

            else:
                print("Invalid selection.")

if __name__ == "__main__":
    app = ShoppingSystem()
    app.run()