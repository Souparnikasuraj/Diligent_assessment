import csv, random
from datetime import datetime, timedelta
from pathlib import Path

random.seed(42)
data_dir = Path('data')
data_dir.mkdir(exist_ok=True)

categories = [
    {"category_id": 1, "category_name": "Electronics"},
    {"category_id": 2, "category_name": "Home & Kitchen"},
    {"category_id": 3, "category_name": "Sports & Outdoors"},
    {"category_id": 4, "category_name": "Beauty & Wellness"},
    {"category_id": 5, "category_name": "Books & Media"},
]

with (data_dir / 'categories.csv').open('w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=['category_id','category_name'])
    writer.writeheader()
    writer.writerows(categories)

adjectives = [
    'Premium','Compact','Wireless','Eco','Smart','Classic','Modern','Travel','Deluxe','Essential',
    'Heritage','Urban','Outdoor','Studio','Signature','Herbal','Pro','Lite','Gourmet','Explorer'
]
items = [
    'Headphones','Speaker','Air Fryer','Espresso Maker','Yoga Mat','Trail Shoes','Camping Stove','LED Lamp',
    'Blender','Cookware Set','Skincare Kit','Beard Trimmer','Electric Toothbrush','E-reader','Notebook',
    'Water Bottle','Action Camera','Fitness Tracker','Massage Gun','Desk Organizer','Laptop Stand','Camera Lens',
    'Cycling Helmet','Sleeping Bag','Tent','Resistance Bands','Foam Roller','Running Shorts','Dumbbell Set',
    'Body Lotion','Face Serum','Hair Dryer','Makeup Brush Set','Lip Balm','Cookbook','Mystery Novel','Travel Guide',
    'Bluetooth Adapter','Gaming Mouse','Mechanical Keyboard','Monitor Stand','Portable Charger','Smartwatch',
    'Wireless Router','VR Headset','Soundbar','Projector','Coffee Grinder','Slow Cooker','Dutch Oven','Chef Knife',
    'Cutting Board','Cast Iron Skillet','Vacuum Sealer','Air Purifier','Humidifier','Robot Vacuum','Garden Tools',
    'Patio Heater','Picnic Basket','Hiking Backpack','Kayak Paddle','Golf Wedges','Baseball Glove','Soccer Ball',
    'Basketball','Tennis Racket','Sunscreen Pack','Shampoo Duo','Conditioner Set','Perfume Oil','Candle Set',
    'Self-care Journal','Mindfulness Cards','Photo Book','Cookbook Stand','Notebook Set'
]

num_products = 90
product_rows = []
used_names = set()
for pid in range(1, num_products + 1):
    while True:
        name = f"{random.choice(adjectives)} {random.choice(items)}"
        if name not in used_names:
            used_names.add(name)
            break
    category_id = random.choice(categories)['category_id']
    price_cents = random.randint(800, 25000)
    product_rows.append({
        'product_id': pid,
        'product_name': name,
        'category_id': category_id,
        'price': f"{price_cents/100:.2f}"
    })

with (data_dir / 'products.csv').open('w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=['product_id','product_name','category_id','price'])
    writer.writeheader()
    writer.writerows(product_rows)

first_names = ['Olivia','Liam','Emma','Noah','Ava','Sophia','Mason','Isabella','Ethan','Mia','Lucas','Charlotte','Amelia','Harper','Elijah','Logan','Evelyn','Abigail','Henry','Sebastian','Scarlett','Mateo','Aria','Sofia','Levi','Penelope','Hazel','Aurora','Wyatt','Ella','Hudson','Nora','Carter','Luna','Aiden','Chloe','Jack','Layla','Daniel','Zoey','Santiago','Victoria','Caleb','Hannah','Josiah','Naomi','Miles','Stella','Lincoln','Paisley']
last_names = ['Anderson','Bennett','Clark','Diaz','Edwards','Foster','Garcia','Harris','Ingram','Johnson','Kim','Lopez','Miller','Nguyen','Owens','Perez','Quinn','Roberts','Sanders','Turner','Upton','Vasquez','Walker','Xu','Young','Zimmerman','Baker','Coleman','Davis','Ellis','Fisher','Grant','Howard','Irwin','Jacobs','Keller','Lam','Moore','Nash','Ortega','Patel','Reed','Sims','Thomas','Usher','Vega','Ward','Yates','Zuniga']
cities = ['Seattle','Austin','Chicago','Denver','Boston','Portland','Atlanta','San Diego','Phoenix','Nashville','Minneapolis','Dallas','San Jose','Orlando','Tampa','Kansas City','Cleveland','Detroit','Charlotte','Raleigh']

num_customers = 85
customer_rows = []
for cid in range(1, num_customers + 1):
    first = random.choice(first_names)
    last = random.choice(last_names)
    email = f"{first.lower()}.{last.lower()}{cid}@example.com"
    city = random.choice(cities)
    customer_rows.append({
        'customer_id': cid,
        'first_name': first,
        'last_name': last,
        'email': email,
        'city': city
    })

with (data_dir / 'customers.csv').open('w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=['customer_id','first_name','last_name','email','city'])
    writer.writeheader()
    writer.writerows(customer_rows)

num_orders = 80
target_total_items = 95
extra_items_needed = max(0, target_total_items - num_orders)
order_rows = []
order_item_rows = []
order_item_id = 1
product_price_cents = {row['product_id']: int(float(row['price'])*100) for row in product_rows}
start_date = datetime.now().date() - timedelta(days=365)

for oid in range(1, num_orders + 1):
    customer_id = random.randint(1, num_customers)
    random_days = random.randint(0, 364)
    order_date = start_date + timedelta(days=random_days)
    shipping_fee_cents = random.randint(399, 1599)
    remaining_orders = num_orders - oid
    max_extra_now = min(3, extra_items_needed)
    min_extra_now = max(0, extra_items_needed - remaining_orders * 3)
    if max_extra_now > 0:
        extra_for_order = random.randint(min_extra_now, max_extra_now)
    else:
        extra_for_order = 0
    extra_items_needed -= extra_for_order
    num_items = 1 + extra_for_order
    subtotal = 0
    for _ in range(num_items):
        product_id = random.randint(1, num_products)
        unit_price_cents = product_price_cents[product_id]
        quantity = random.randint(1, 4)
        line_total = quantity * unit_price_cents
        subtotal += line_total
        order_item_rows.append({
            'order_item_id': order_item_id,
            'order_id': oid,
            'product_id': product_id,
            'quantity': quantity,
            'unit_price': f"{unit_price_cents/100:.2f}"
        })
        order_item_id += 1
    total_cents = subtotal + shipping_fee_cents
    order_rows.append({
        'order_id': oid,
        'customer_id': customer_id,
        'order_date': order_date.strftime('%Y-%m-%d'),
        'shipping_fee': f"{shipping_fee_cents/100:.2f}",
        'total_amount': f"{total_cents/100:.2f}"
    })

with (data_dir / 'orders.csv').open('w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=['order_id','customer_id','order_date','shipping_fee','total_amount'])
    writer.writeheader()
    writer.writerows(order_rows)

with (data_dir / 'order_items.csv').open('w', newline='') as f:
    writer = csv.DictWriter(f, fieldnames=['order_item_id','order_id','product_id','quantity','unit_price'])
    writer.writeheader()
    writer.writerows(order_item_rows)
