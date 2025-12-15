product_name = input("Enter product name: ")
price = float(input("Enter product price: "))
quantity = int(input("Enter quantity: "))
member_input = int(input("Are you a member? (1 for Yes, 0 for No): "))

is_member = bool(member_input)

total_cost = price * quantity

if is_member:
    final_amount = total_cost * 0.90
else:
    final_amount = total_cost

print("\n------- Shopping Bill -------")
print("Product Name : " + product_name)
print("Price        : " + str(price))
print("Quantity     : " + str(quantity))
print("Member       : " + str(is_member))
print("Total Cost   : " + str(total_cost))
print("Final Amount : " + str(final_amount))

print("\n------- Data Types -------")
print("Type of product_name : " + str(type(product_name)))
print("Type of price        : " + str(type(price)))
print("Type of quantity     : " + str(type(quantity)))
print("Type of is_member    : " + str(type(is_member)))
print("Type of final_amount : " + str(type(final_amount)))