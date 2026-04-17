
def p_o(items, customer_data, d, t_type):
    # Price calculation
    total = 0
    for i in items:
        total += i['p'] * i['q']

    # Discount logic
    if d == "VIP":
        total = total * 0.9
    elif d == "SALE10":
        total = total - (total * 0.1)

    # Taxes (duplicated code logic)
    if t_type == "UA":
        total = total + (total * 0.2)
    elif t_type == "US":
        total = total + (total * 0.08)

    # Output customer information
    print("Customer: " + customer_data[0] + " " + customer_data[1])
    print("Address: " + customer_data[2] + ", " + customer_data[3])

    # Complex shipping logic
    if total > 1000:
        if t_type == "UA":
            shipping = 0
        else:
            shipping = 50
    else:
        shipping = 100

    final_price = total + shipping
    print("Total to pay: " + str(final_price))

    # Dead code
    unused_var = 100

    return final_price


# Example call
data = ["Ivan", "Ivanov", "Kyiv", "01001"]
items = [{'p': 500, 'q': 2}, {'p': 100, 'q': 1}]
p_o(items, data, "VIP", "UA")
