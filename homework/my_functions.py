# Emerson Hinson

def count_expensive_items(prices):
    """
    Takes a list of item prices and returns the count of how many 
    items cost more than $50.
    """
    expensive_count=0
    for price in prices:
        if price>50:
            expensive_count+=1
    return expensive_count

def create_coupon(item_name, original_price, discount_percent):
    """
    Creates a string showing the new price after a percentage discount is applied.
    """
    reduction=original_price*(discount_percent/100)
    new_price=original_price-reduction
    # Used str() type cast to convert the math results into text to print
    return "The " + item_name + " is now only $" + str(new_price) + "! WOWZA!!!"

# --- Test Calls for count_expensive_items ---
print("Testing count_expensive_items:")
# Test 1: Should find three items (60, 100, 55)
print(count_expensive_items([10, 60, 20, 100, 55])) 
# Test 2: Should find zero items
print(count_expensive_items([5, 12, 40]))           
# Test 3: Should find one item
print(count_expensive_items([51]))                  
print("-" * 20)

# --- Test Calls for create_coupon ---
print("Testing create_coupon:")
# Test 1: $20 item with 25% off ($5 discount)
print(create_coupon("Book", 20, 25))             
# Test 2: $100 item with 10% off ($10 discount)
print(create_coupon("Handbag", 100, 10))         
# Test 3: $5 item with 0% off
print(create_coupon("Soup", 5, 0))