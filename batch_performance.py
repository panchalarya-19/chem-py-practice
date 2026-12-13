print("***BATCH PERFORMANCE REPORT***")

feed = float(input("Enter the raw material feed (kg): "))

theoritical_product = float(input("Enter the theoretical product (kg): "))

actual_product = float(input("Enter the actual product (kg): "))

minimum_yield = 85.0

if feed <= 0 or theoritical_product <= 0:
    print("Error: Feed and theoretical product must be positive values.")
elif actual_product < 0 or actual_product > feed:
    print("Error: Actual product must be a non-negative value and cannot exceed the feed.")
else:
    product_yield_percentage = (actual_product / theoritical_product) * 100
    production_loss = theoritical_product - actual_product
    feed_to_product_ratio = (actual_product / feed) * 100

    print(f"\n--Performance Report--")
    print(f"Feed: {feed:.2f} kg")
    print(f"Theoretical Product: {theoritical_product:.2f} kg")
    print(f"Actual Product/Feed Ratio: {feed_to_product_ratio:.2f}%")

    
    if product_yield_percentage >= minimum_yield:
        print("Batch performance is acceptable.")
    else:
        print("Batch performance is not acceptable.")