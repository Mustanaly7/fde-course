# Question 1 ---Delivery Charge----

# customerName = "Karachi Crafts"
# LampsQuantity = 3
# Price = 2400
# DeliveryCost = 350

# orderTotal = LampsQuantity * Price + DeliveryCost

# print(f"Total Price: {orderTotal} Type: {type(orderTotal)}")

# Question 2 ---Sales Tax----

# subTotal = 7200
# salesTax = 0.18
# taxAmount = subTotal * salesTax
# totalAmount = subTotal + taxAmount
# print(f"Tax on Sub Total: {taxAmount}, Type of Tax: {type(taxAmount)}, Total Amount (Taxed) {totalAmount}")

# taxAmount is float because it includes decimal numbers, while subTotal has whole numbers or just integers

# Question 3 ---Splitting a bill----

# dinnerBill = 4750
# persons = 4

# print(f"Share per friend: {dinnerBill / persons}")
# print(f"Whole Number Share per friend: {dinnerBill // persons}")
# print(f"Rupees Left Over: {dinnerBill % persons}")

# Question 4 ---Discount and tax----

# phoneCost = 15000
# discount = 0.10
# tax = 0.18

# discountAmountFirst = (phoneCost - (phoneCost * discount))
# total_DiscountAmount_First = (discountAmountFirst + (discountAmountFirst * tax))
# print(f"Total Amount after applying Discount then Tax: {total_DiscountAmount_First}")

# taxAmountFirst = (phoneCost + (phoneCost * tax))
# total_TaxAmount_First = (taxAmountFirst - (taxAmountFirst * discount))
# print(f"Total Amount after applying Tax then Discount: {total_TaxAmount_First}")

# they give the same result because multiplying the 0.90 and 1.18 in either order gives the same result

# Question 5 ---Packing Boxes----

# numberOfItems = 24
# numberOfItems = 23
# boxCapacity = 6
# boxShippingCost = 120

# fullBoxes = numberOfItems / boxCapacity
# numberOfItemsLeft = numberOfItems % boxCapacity
# numberOfBoxesNeeded = -(-numberOfItems // boxCapacity)

# totalShippingCost = numberOfBoxesNeeded * boxShippingCost

# print(f"Number of Full boxes: {fullBoxes}")
# print(f"Number of Items Left: {numberOfItemsLeft}")
# print(f"Number of Boxes Needed: {numberOfBoxesNeeded}")
# print(f"Total Shipping Cost: {totalShippingCost}")
