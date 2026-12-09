try:
    cname = input("Enter customer name : ")
    if cname == "":
        raise ValueError("Customer name should not be empty")
        
    tickets = int(input("EnterNumber of Tickets : "))
    if tickets <= 0:
        raise ValueError("Number of tickets should be greater than 0")
        
    price = int(input("Enter tickets price : "))
    if price <= 0:
        raise ValueError("Ticket price should be greater than 0.")
        
    # Calculate total cost
    total = tickets * price
    
    # Display booking details
    print("\n----- Movie Ticket Booking -----")
    print("Customer Name:", cname)
    print("Number of Tickets:", tickets)
    print("Ticket Price:", price)
    print("Total Ticket Cost:", total)

except ValueError as e:
    print("Error:", e)

except Exception:
    print("Invalid input type")