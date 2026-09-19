# program which randomly generates a city, category, payment method, customer segment for the data set creationn.

import random 

import numpy as np
cities = ["München", "Frankfurt", "Emden", "Dortmund", "Stuttgart", "Berlin", "Hamburg", "Köln", "Leipzig", "Dresden"]
categories = ["Electronics", "Clothing", "Home & Kitchen", "Books", "Sports"]
payment_methods = ["Credit Card", "Debit Card", "Cash on Delivery", "Net Banking"]
customer_segments = ["Regular", "Premium", "VIP"]

def generate_random_data():
    city = random.choice(cities)
    category = random.choice(categories)
    payment_method = random.choice(payment_methods)
    customer_segment = random.choice(customer_segments)
    print(f"City: {city}, Category: {category}, Payment Method: {payment_method}, Customer Segment: {customer_segment}")
    return city, category, payment_method, customer_segment


if __name__ == "__main__":
    res_array=np.array(generate_random_data())
    print(res_array)
    