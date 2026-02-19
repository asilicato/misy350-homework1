# =========================
# Smart Coffee Kiosk (CRUD)
# =========================

# -------------------------
# Data Model (In Memory)
# -------------------------
inventory = [
    {"item_id": 1, "name": "Espresso", "unit_price": 2.50, "stock": 40},
    {"item_id": 2, "name": "Latte", "unit_price": 4.25, "stock": 25},
    {"item_id": 3, "name": "Cold Brew", "unit_price": 3.75, "stock": 30},
    {"item_id": 4, "name": "Mocha", "unit_price": 4.50, "stock": 20},
    {"item_id": 5, "name": "Blueberry Muffin", "unit_price": 2.95, "stock": 18},
]

orders = [
    {"order_id": "Order_101", "item_id": 2, "quantity": 2, "status": "Placed", "total": 8.50},
    {"order_id": "Order_102", "item_id": 3, "quantity": 1, "status": "Placed", "total": 3.75},
]



# Helper Functions (IPO-friendly)

def find_inventory_item_by_id(search_item_id):
    # Process: Find inventory item by id
    for inventory_item in inventory:
        if inventory_item["item_id"] == search_item_id:
            return inventory_item
    return None


def find_inventory_item_by_name(search_name):
    # Process: Find inventory item by name (case-insensitive)
    for inventory_item in inventory:
        if inventory_item["name"].lower() == search_name.lower():
            return inventory_item
    return None


def find_order_by_id(search_order_id):
    # Process: Find order by order_id
    for order in orders:
        if order["order_id"] == search_order_id:
            return order
    return None


def generate_next_order_id():
    # Process: Generate a new unique order_id like Order_103, Order_104, ...
    max_number_found = 100
    for order in orders:
        order_id_text = order["order_id"]  # e.g., "Order_101"
        if order_id_text.startswith("Order_"):
            number_part = order_id_text.replace("Order_", "")
            if number_part.isdigit():
                order_number = int(number_part)
                if order_number > max_number_found:
                    max_number_found = order_number
    return f"Order_{max_number_found + 1}"


def print_inventory():
    # Output: Print inventory nicely
    print("\nCurrent Inventory:")
    for inventory_item in inventory:
        print(
            f"- ID {inventory_item['item_id']}: {inventory_item['name']} | "
            f"${inventory_item['unit_price']:.2f} | Stock: {inventory_item['stock']}"
        )


def print_orders():
    # Output: Print orders nicely
    print("\nCurrent Orders:")
    for order in orders:
        print(
            f"- {order['order_id']} | Item ID: {order['item_id']} | Qty: {order['quantity']} | "
            f"Status: {order['status']} | Total: ${order['total']:.2f}"
        )


# Query 0: View all items in the inventory with stock less than 20.

# 1. Input:
low_stock_threshold = 20

# 2. Process: Find low inventory stocks
low_stock_items = []
for inventory_item in inventory:
    if inventory_item["stock"] < low_stock_threshold:
        low_stock_items.append(inventory_item)

# 3. Output:
print("Query 0 Results: Items with stock less than 20")
if len(low_stock_items) > 0:
    for inventory_item in low_stock_items:
        print(f"- {inventory_item['name']}: {inventory_item['stock']}")
else:
    print("No low stock items.")



# Query 1: Place a new order for an item and quantity.

# 1. Input:
print_inventory()
item_id = int(input("\nEnter the Item ID to order: "))
quantity = int(input("Enter the quantity: "))

# 2. Process: Validate and create order
selected_item = find_inventory_item_by_id(item_id)

if selected_item is None:
    # 3. Output:
    print("Order failed: Item ID not found.")
else:
    if quantity <= 0:
        print("Order failed: Quantity must be greater than 0.")
    elif selected_item["stock"] < quantity:
        print("Order failed: Not enough stock available.")
    else:
        # Reduce stock
        selected_item["stock"] = selected_item["stock"] - quantity

        # Calculate total
        order_total = quantity * selected_item["unit_price"]

        # Create a new order id
        new_order_id = generate_next_order_id()

        # Record the order
        new_order = {
            "order_id": new_order_id,
            "item_id": item_id,
            "quantity": quantity,
            "status": "Placed",
            "total": round(order_total, 2),
        }
        orders.append(new_order)

        # 3. Output:
        print(f"Order placed successfully! New Order ID: {new_order_id}")
        print(f"Total: ${order_total:.2f}")
        print(f"Updated stock for {selected_item['name']}: {selected_item['stock']}")



# Query 2: View all orders placed for a particular item — prompt the user to enter the item name.

# 1. Input:
search_item = input("\nEnter the item name to search (e.g. 'Latte'): ")

# 2. Process: Find orders for item
matched_item = find_inventory_item_by_name(search_item)

if matched_item is None:
    # 3. Output:
    print("No item found with that name.")
else:
    matched_item_id = matched_item["item_id"]

    matching_orders = []
    for order in orders:
        if order["item_id"] == matched_item_id:
            matching_orders.append(order)

    # 3. Output:
    print(f"Query 2 Results: Orders for {matched_item['name']}")
    if len(matching_orders) == 0:
        print("No orders found for this item.")
    else:
        for order in matching_orders:
            print(
                f"- {order['order_id']} | Qty: {order['quantity']} | "
                f"Status: {order['status']} | Total: ${order['total']:.2f}"
            )


# Query 3: Calculate and print the total number of orders placed for "Cold Brew".

# 1. Input:
target_item_name = "Cold Brew"

# 2. Process: Count orders
cold_brew_item = find_inventory_item_by_name(target_item_name)

cold_brew_order_count = 0
if cold_brew_item is not None:
    for order in orders:
        if order["item_id"] == cold_brew_item["item_id"]:
            cold_brew_order_count += 1

# 3. Output:
print(f"\nQuery 3 Results: Total number of orders placed for '{target_item_name}'")
print(cold_brew_order_count)



# Query 4: Prompt the user to enter an item id and new quantity. Update the item stock quantity.

# 1. Input:
print_inventory()
item_id = int(input("\nEnter ID of item to update: "))
new_stock = int(input("Enter new stock quantity: "))

# 2. Process: Validate and update stock
item_to_update = find_inventory_item_by_id(item_id)

if item_to_update is None:
    # 3. Output:
    print("Update failed: Item ID not found.")
else:
    if new_stock < 0:
        print("Update failed: Stock cannot be negative.")
    else:
        item_to_update["stock"] = new_stock
        # 3. Output:
        print(f"Stock updated successfully for {item_to_update['name']}. New stock: {item_to_update['stock']}")




# Query 5: Cancel an order and restore stock.

# 1. Input:
print_orders()
cancel_order_id = input("\nEnter Order ID to cancel: ")

# 2. Process: Cancel order and restore stock
order_to_cancel = find_order_by_id(cancel_order_id)

if order_to_cancel is None:
    # 3. Output:
    print("Cancel failed: Order ID not found.")
else:
    if order_to_cancel["status"] == "Cancelled":
        print("Cancel failed: Order is already cancelled.")
    else:
        # Change order status
        order_to_cancel["status"] = "Cancelled"

        # Restore stock
        restore_item_id = order_to_cancel["item_id"]
        restore_quantity = order_to_cancel["quantity"]

        inventory_item = find_inventory_item_by_id(restore_item_id)
        if inventory_item is not None:
            inventory_item["stock"] = inventory_item["stock"] + restore_quantity

        # 3. Output:
        print(f"Order {cancel_order_id} cancelled successfully.")
        if inventory_item is not None:
            print(f"Restored {restore_quantity} units to {inventory_item['name']}. New stock: {inventory_item['stock']}")
        else:
            print("Warning: Item not found to restore stock.")

print("\n--- End of Program Run ---")