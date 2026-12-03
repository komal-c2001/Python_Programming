
balance = 10000
try:
    amount = input("Enter withdrawal amount: ")
    amount = int(amount)
    if amount <= 0:
        raise ValueError("Amount must be positive")
    if amount > balance:
        raise Exception("Insufficient balance")
    balance -= amount
    print("Withdrawal successful!")
except ValueError as e:
    print("Invalid amount:", e)
except Exception as e:
    print("Error:", e)
else:
    print("Transaction completed successfully")
finally:
    print("Available balance:", balance)
    print("Thank you for using ATM")
