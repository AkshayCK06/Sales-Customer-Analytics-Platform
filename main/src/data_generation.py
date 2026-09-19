import random




first_names = [
    "Anna",
    "Michael",
    "David",
    "Laura",
    "Sophie",
    "Daniel",
    "Emma",
    "Thomas",
    "Julia",
    "Max"
]

last_names = [
    "Muller",
    "Schmidt",
    "Schneider",
    "Fischer",
    "Weber",
    "Meyer",
    "Wagner",
    "Becker",
    "Hoffmann",
    "Koch"
]

genders = [
    "Male",
    "Female"
]

cities = [
    "München", "Frankfurt", "Emden", "Dortmund", "Stuttgart", "Berlin", "Hamburg", "Köln", "Leipzig", "Dresden"
]

customer_segments = [
    "New",
    "Regular",
    "Premium"
]

def generate_customer_data():
    customers=[]
    for i in range(1000):
        customer = {
            "customer_id": "C" + str(random.randint(10000, 99999)),
            "first_name": random.choice(first_names),
            "last_name": random.choice(last_names),
            "gender": random.choice(genders),
            "age": random.randint(18, 70),
            "city": random.choice(cities),
            "customer_segment": random.choice(customer_segments)
        }
        customers.append(customer)
    return customers   
 


