# Predefined dictionary of groceries with their prices (in Birr)
groceries = {
    "banana": 70,
    "milk": 70,
    "bread": 20,
    "egg": 25
}
# Dictionary to store the user's shopping cart
cart = {}
print("\nWelcome")
print("Available items:")
# Display each grocery item with its price
for item, price in groceries.items():
    print(f"{item} - {price} Birr")
    print("\nType the item name")
    print("Type 'checkout' to finish.\n")
while True:
 # Ask the user to enter an item
    choice = input("Enter item: ").strip().lower() # remove extra 
#spaces and make lowercase for consistency
 # If the user types "checkout", exit the loop
    if choice == "checkout":
        break
 # If the item is valid (exists in groceries list)
    elif choice in groceries:
        try:
 # Ask for quantity of the selected item
            qty = int(input(f"Enter quantity for {choice}: "))
 # Ensure the quantity is positive
            if qty <= 0:
                print("Quantity must be positive.")
                continue
 # Update cart with the item quantity
 # cart.get(choice, 0) ensures previous quantity is 
 #added iteratively
            cart[choice] = cart.get(choice, 0) + qty
            print(f"Added {qty} {choice}(s) to your cart.\n")
        except ValueError:
 # Handles non-numeric input for quantity
            print("Invalid quantity\n")
    else:
 # If the entered item does not exist
        print("Item not found\n")
# display final bill
print("\nFinal Bill")
total = 0
# Calculate subtotal for each item and total bill
for item, qty in cart.items():
    price = groceries[item] 
    subtotal = price * qty 
    total += subtotal 
    
    print(f"{item} x {qty} = {subtotal} Birr")
# Display final total
print(f"Total: {total} Birr")
print("Thank you")