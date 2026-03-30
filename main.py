import random

products = {}
cart = {}
orders = []
order_id_counter = 1

# Add product
def add_product():
    pid = input("Enter Product ID: ")
    if pid in products:
        print("❌ Duplicate ID")
        return
    name = input("Enter Name: ")
    stock = int(input("Enter Stock: "))
    products[pid] = {"name": name, "stock": stock}
    print("✅ Product added")

# View products
def view_products():
    print("\n📦 Products:")
    for pid, p in products.items():
        print(pid, p)

# Add to cart
def add_to_cart():
    pid = input("Product ID: ")
    qty = int(input("Quantity: "))

    if pid not in products:
        print("❌ Invalid product")
        return

    if products[pid]["stock"] < qty:
        print("❌ Not enough stock")
        return

    products[pid]["stock"] -= qty  # reserve stock
    cart[pid] = cart.get(pid, 0) + qty
    print("✅ Added to cart")

# Remove from cart
def remove_from_cart():
    pid = input("Product ID to remove: ")
    if pid in cart:
        qty = cart[pid]
        products[pid]["stock"] += qty  # release stock
        del cart[pid]
        print("✅ Removed from cart")
    else:
        print("❌ Not in cart")

# View cart
def view_cart():
    print("\n🛒 Cart:")
    for pid, qty in cart.items():
        print(pid, "Qty:", qty)

# Place order
def place_order():
    global order_id_counter

    if not cart:
        print("❌ Cart is empty")
        return

    total = sum(qty * 100 for qty in cart.values())  # dummy price
    print(f"💰 Total: {total}")

    print("Processing payment...")
    success = random.choice([True, False])

    if success:
        order = {
            "order_id": order_id_counter,
            "items": cart.copy(),
            "status": "PAID"
        }
        orders.append(order)
        order_id_counter += 1
        cart.clear()
        print("✅ Order placed successfully")
    else:
        # rollback
        for pid, qty in cart.items():
            products[pid]["stock"] += qty
        cart.clear()
        print("❌ Payment failed → Stock restored")

# View orders
def view_orders():
    print("\n📄 Orders:")
    for o in orders:
        print(o)

# Low stock alert
def low_stock():
    print("\n⚠️ Low Stock (<5):")
    for pid, p in products.items():
        if p["stock"] < 5:
            print(pid, p)

# Menu
while True:
    print("\n==== MENU ====")
    print("1.Add Product")
    print("2.View Products")
    print("3.Add to Cart")
    print("4.Remove from Cart")
    print("5.View Cart")
    print("6.Place Order")
    print("7.View Orders")
    print("8.Low Stock Alert")
    print("0.Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        add_product()
    elif choice == "2":
        view_products()
    elif choice == "3":
        add_to_cart()
    elif choice == "4":
        remove_from_cart()
    elif choice == "5":
        view_cart()
    elif choice == "6":
        place_order()
    elif choice == "7":
        view_orders()
    elif choice == "8":
        low_stock()
    elif choice == "0":
        print("👋 Exiting...")
        break
    else:
        print("❌ Invalid choice")