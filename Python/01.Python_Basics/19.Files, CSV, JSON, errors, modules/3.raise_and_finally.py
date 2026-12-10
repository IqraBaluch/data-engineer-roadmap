amount = -1
total = 0
try:
    if amount < 0:
        raise ValueError("Amount can not be negative")
    
except ValueError:
    print("Amount can not be negative")

finally:
    print("Validation finished")

