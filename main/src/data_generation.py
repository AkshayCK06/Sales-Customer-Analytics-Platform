import random
from datetime import date, timedelta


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
    start_date = date(2021, 1, 1)
    end_date = date(2026, 9, 1)
    date_between = (end_date - start_date).days
    for i in range(1000):
        city = random.choices(cities,weights=[20, 18, 10, 12, 12, 8, 8,2,5,5],k=1)[0]
        segment = random.choices(customer_segments,weights=[30, 60, 10],k=1)[0]
        age = int(random.gauss(40, 12))
        age = max(18, min(age, 70))
        registration_date = start_date + timedelta(days=random.randint(0, date_between))
        customer = {
            "customer_id": "C" + str(random.randint(10000, 99999)),
            "first_name": random.choice(first_names),
            "last_name": random.choice(last_names),
            "gender": random.choice(genders),
            "age": random.randint(18, 70),
            "city": random.choice(cities),
            "customer_segment": random.choice(customer_segments),
            "registration_date": registration_date
        }
        customers.append(customer)
    return customers
   
def generate_product_data():
    products = []
    for i in range(100):
        category = random.choice(list(categories.keys()))
        subcategory = random.choice(categories[category])
        minimum, maximum = price_ranges[category]
        unit_price = round(random.uniform(minimum, maximum),2)
        unit_cost = round(unit_price * random.uniform(0.55, 0.80),2)

        product = {
        "product_id": f"P{i + 1:06d}",
        "product_name": f"{subcategory} Product {i + 1}",
        "category": category,
        "subcategory": subcategory,
        "unit_cost": unit_cost,
        "unit_price": unit_price
        }

    products.append(product)


