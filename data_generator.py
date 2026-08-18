"""
Data Generator Module - Smart Canteen Food Pre-Ordering and Queue Management System
Generates realistic datasets for students, menu items, orders, queues, and daily statistics.
"""

import random
import json
import os
from datetime import datetime, timedelta

random.seed(42)

# ─── Constants ───
FIRST_NAMES = ["Arjun", "Priya", "Rahul", "Anita", "Vikram", "Deepika", "Karan", "Sneha",
               "Amit", "Kavya", "Rohan", "Meera", "Varun", "Pooja", "Siddharth", "Ritu",
               "Aditya", "Anjali", "Nikhil", "Swati", "Manish", "Divya", "Suresh", "Lakshmi",
               "Gaurav", "Nisha", "Ravi", "Shreya", "Aakash", "Tanvi", "Sagar", "Nidhi",
               "Vishal", "Kriti", "Akash", "Riya", "Rajesh", "Aarti", "Vivek", "Simran",
               "Ramesh", "Pallavi", "Sandeep", "Shweta", "Kiran", "Megha", "Ajay", "Rekha",
               "Harish", "Sunita", "Ashok", "Vandana", "Sanjay", "Geeta", "Dinesh", "Anita",
               "Mukesh", "Bharati", "Rakesh", "Shailaja", "Praveen", "Usha", "Vinod", "Smita",
               "Manoj", "Rashmi", "Ajith", "Radha", "Sunil", "Kavitha", "Rajiv", "Madhu",
               "Chandan", "Seema", "Dhanraj", "Urmila", "Ganesh", "Vidya", "Kishan", "Mamta",
               "Devendra", "Neha", "Hemant", "Preeti", "Kapil", "Jaya", "Tarun", "Shobha",
               "Naresh", "Chandni", "Yash", "Rohini", "Abhishek", "Aarti", "Bhaskar", "Deepali",
               "Dheeraj", "Komal", "Eeshan", "Nikita", "Firoz", "Parul", "Gautam", "Ruchika"]

LAST_NAMES = ["Sharma", "Patel", "Singh", "Gupta", "Reddy", "Kumar", "Rao", "Nair",
              "Jain", "Mehta", "Verma", "Choudhary", "Mishra", "Yadav", "Pandey", "Desai",
              "Chopra", "Saxena", "Bhatt", "Iyer", "Pillai", "Chatterjee", "Bose", "Sen",
              "Das", "Ghosh", "Malhotra", "Khanna", "Agarwal", "Srivastava", "Tripathi",
              "Dubey", "Goyal", "Bansal", "Arora", "Talwar", "Sethi", "Lamba", "Bajaj",
              "Dutta", "Sinha", "Thakur", "Rajput", "Bhardwaj", "Kulkarni", "Deshmukh",
              "Joshi", "Hegde", "Naidu", "Varma"]

DEPARTMENTS = ["CSE", "ECE", "EEE", "ME", "CE", "IT"]

FOOD_CATEGORIES = {
    "Breakfast": ["Idli", "Dosa", "Poha", "Upma", "Sandwich", "Paratha", "Bread Butter", "Tea", "Coffee", "Milk"],
    "Lunch": ["Dal Rice", "Chapati Curry", "Chicken Biryani", "Veg Biryani", "Idli Sambar", "Rice Bath", "Egg Fried Rice", "Paneer Tikka", "Rajma Chawal", "Mutton Curry"],
    "Snacks": ["Samosa", "Pav Bhaji", "Burger", "Pizza", "Maggi", "Cutlet", "Pakora", "Spring Roll", "Vada Pav", "Noodles"],
    "Beverages": ["Tea", "Coffee", "Lassi", "Buttermilk", "Fresh Juice", "Cold Coffee", "Green Tea", "Lemonade", "Mango Shake", "Cola"],
    "Desserts": ["Gulab Jamun", "Ice Cream", "Kheer", "Halwa", "Jalebi", "Brownie", "Cake", "Rasgulla", "Payasam", "Kulfi"]
}

LOCATIONS = ["Main Building", "Engineering Block A", "Engineering Block B", "Science Block",
             "Library", "Hostel Complex", "Sports Ground", "Admin Building", "Auditorium",
             "Gymnasium", "Parking Area", "Garden Area"]

ORDER_STATUSES = ["Pending", "Confirmed", "Preparing", "Ready", "Completed", "Cancelled"]
PICKUP_METHODS = ["Pickup Counter", "Delivery to Desk", "Self-Service"]
PAYMENT_METHODS = ["UPI", "Card", "Cash", "Wallet"]

def generate_students(num=120):
    """Generate student profiles"""
    students = []
    used_names = set()
    for i in range(1, num + 1):
        while True:
            fname = random.choice(FIRST_NAMES)
            lname = random.choice(LAST_NAMES)
            full = f"{fname} {lname}"
            if full not in used_names:
                used_names.add(full)
                break
        student = {
            "student_id": f"STU{i:04d}",
            "name": full,
            "roll_number": f"21W{random.choice(DEPARTMENTS)}{i:03d}",
            "department": random.choice(DEPARTMENTS),
            "year": random.choice([1, 2, 3, 4]),
            "email": f"{fname.lower()}.{lname.lower()}@college.edu",
            "phone": f"+91-{random.randint(70000,99999)}-{random.randint(100000,999999)}"
        }
        students.append(student)
    return students

def generate_menu():
    """Generate canteen menu with 50 items"""
    menu = []
    item_id = 1
    for category, items in FOOD_CATEGORIES.items():
        meal_time = "Breakfast" if category == "Breakfast" else ("Lunch" if category == "Lunch" else "All Day")
        for item in items:
            base_price = random.randint(20, 300)
            menu_item = {
                "item_id": f"ITEM{item_id:03d}",
                "name": item,
                "category": category,
                "meal_time": meal_time,
                "price": base_price,
                "is_veg": random.choice([True, False]),
                "calories": random.randint(100, 800),
                "preparation_time_min": random.randint(2, 20),
                "is_available": True,
                "daily_stock": random.randint(30, 100),
                "rating": round(random.uniform(3.0, 5.0), 1),
                "total_orders": 0
            }
            menu.append(menu_item)
            item_id += 1
    return menu

def generate_orders(students, menu, num=500):
    """Generate food orders"""
    orders = []
    for i in range(1, num + 1):
        student = random.choice(students)
        # Select 1-4 items for this order
        num_items = random.randint(1, 4)
        selected_items = random.sample(menu, num_items)
        total_amount = sum(item["price"] for item in selected_items)

        order_time = random.randint(8, 15)
        order_minute = random.randint(0, 59)
        order_time_str = f"{order_time:02d}:{order_minute:02d}"

        delivery_minutes = random.randint(5, 30)

        order = {
            "order_id": f"ORD{i:04d}",
            "student_id": student["student_id"],
            "student_name": student["name"],
            "department": student["department"],
            "items": [{"item_id": it["item_id"], "name": it["name"], "quantity": random.randint(1,3),
                       "price": it["price"]} for it in selected_items],
            "total_amount": total_amount,
            "order_time": order_time_str,
            "order_date": f"2025-07-{random.randint(1,30):02d}",
            "meal_type": random.choice(["Breakfast", "Lunch", "Snacks", "Beverages"]),
            "status": random.choice(ORDER_STATUSES),
            "pickup_location": random.choice(["Main Counter", "Snack Counter", "Beverage Station"]),
            "pickup_method": random.choice(PICKUP_METHODS),
            "payment_method": random.choice(PAYMENT_METHODS),
            "queue_position": random.randint(1, 50),
            "estimated_delivery_min": delivery_minutes,
            "actual_delivery_min": max(0, delivery_minutes + random.randint(-5, 10)),
            "is_vegetarian": all(it["is_veg"] for it in selected_items),
            "rating_given": round(random.uniform(1, 5), 1) if random.random() > 0.3 else None,
            "feedback": random.choice(["Excellent", "Good", "Average", "Below Average", ""]) if random.random() > 0.3 else ""
        }
        orders.append(order)
        # Update menu item total_orders
        for it in selected_items:
            it["total_orders"] += 1
    return orders

def generate_daily_statistics(menu, orders, days=30):
    """Generate daily operational statistics"""
    daily_stats = []
    base_date = datetime(2025, 7, 1)

    for day in range(days):
        current_date = base_date + timedelta(days=day)
        day_orders = [o for o in orders if o["order_date"] == current_date.strftime("%Y-%m-%d")]

        daily_stats.append({
            "date": current_date.strftime("%Y-%m-%d"),
            "day_name": current_date.strftime("%A"),
            "total_orders": len(day_orders),
            "total_revenue": sum(o["total_amount"] for o in day_orders),
            "completed_orders": len([o for o in day_orders if o["status"] == "Completed"]),
            "cancelled_orders": len([o for o in day_orders if o["status"] == "Cancelled"]),
            "peak_hour": random.choice(["12:00-13:00", "13:00-14:00", "14:00-15:00"]),
            "avg_queue_length": random.randint(5, 40),
            "avg_wait_time_min": round(random.uniform(5, 25), 1),
            "total_students_served": len(set(o["student_id"] for o in day_orders)),
            "food_wastage_percentage": round(random.uniform(2, 15), 1),
            "customer_satisfaction": round(random.uniform(3.5, 5.0), 2),
            "avg_rating": round(random.uniform(3.0, 5.0), 2),
            "veg_orders": len([o for o in day_orders if o["is_vegetarian"]]),
            "non_veg_orders": len([o for o in day_orders if not o["is_vegetarian"]]),
            "pre_order_percentage": round(random.uniform(60, 90), 1),
            "walk_in_percentage": round(random.uniform(10, 40), 1)
        })

    return daily_stats

def generate_queue_data(orders):
    """Generate queue management data"""
    queues = []
    time_slots = ["08:00-09:00", "09:00-10:00", "10:00-11:00", "11:00-12:00",
                  "12:00-13:00", "13:00-14:00", "14:00-15:00", "15:00-16:00"]

    for slot in time_slots:
        slot_orders = [o for o in orders if slot.split("-")[0] <= o["order_time"] < slot.split("-")[1]]
        queues.append({
            "time_slot": slot,
            "total_orders": len(slot_orders),
            "avg_queue_length": random.randint(3, 35),
            "avg_wait_time_min": round(random.uniform(3, 25), 1),
            "max_queue_length": random.randint(10, 50),
            "orders_completed": max(0, len(slot_orders) - random.randint(0, 5)),
            "peak_indicator": "PEAK" if slot in ["12:00-13:00", "13:00-14:00"] else "NORMAL"
        })

    return queues

def generate_inventory_data(menu):
    """Generate inventory tracking data"""
    inventory = []
    for item in menu:
        remaining_stock = max(0, item["daily_stock"] - item["total_orders"])
        inventory.append({
            "item_id": item["item_id"],
            "item_name": item["name"],
            "category": item["category"],
            "daily_stock": item["daily_stock"],
            "total_orders": item["total_orders"],
            "remaining_stock": remaining_stock,
            "is_available": remaining_stock > 0,
            "stock_status": "Available" if remaining_stock > 5 else ("Low Stock" if remaining_stock > 0 else "Out of Stock"),
            "reorder_required": remaining_stock <= 10
        })
    return inventory

def generate_revenue_summary(daily_stats):
    """Generate revenue summary"""
    total_revenue = sum(d["total_revenue"] for d in daily_stats)
    meal_revenue = {}
    category_revenue = {}

    for stat in daily_stats:
        if stat["day_name"] in ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]:
            meal_revenue["Weekday"] = meal_revenue.get("Weekday", 0) + stat["total_revenue"]
        else:
            meal_revenue["Weekend"] = meal_revenue.get("Weekend", 0) + stat["total_revenue"]

    return {
        "total_revenue": total_revenue,
        "avg_daily_revenue": round(total_revenue / len(daily_stats), 2) if daily_stats else 0,
        "max_daily_revenue": max(d["total_revenue"] for d in daily_stats) if daily_stats else 0,
        "min_daily_revenue": min(d["total_revenue"] for d in daily_stats) if daily_stats else 0,
        "total_orders_all_time": sum(d["total_orders"] for d in daily_stats),
        "avg_orders_per_day": round(sum(d["total_orders"] for d in daily_stats) / len(daily_stats), 2) if daily_stats else 0,
        "weekday_revenue": meal_revenue.get("Weekday", 0),
        "weekend_revenue": meal_revenue.get("Weekend", 0)
    }

def run_data_generation():
    """Main data generation function"""
    print("=" * 60)
    print("SMART CANTEEN FOOD PRE-ORDERING & QUEUE MANAGEMENT SYSTEM")
    print("Data Generation Module")
    print("=" * 60)

    # Generate datasets
    print("\n[1/6] Generating student profiles...")
    students = generate_students(120)
    print(f"      Generated {len(students)} student profiles")

    print("[2/6] Generating canteen menu...")
    menu = generate_menu()
    print(f"      Generated {len(menu)} menu items across {len(FOOD_CATEGORIES)} categories")

    print("[3/6] Generating food orders...")
    orders = generate_orders(students, menu, 500)
    print(f"      Generated {len(orders)} orders")

    print("[4/6] Generating daily statistics...")
    daily_stats = generate_daily_statistics(menu, orders, 30)
    print(f"      Generated {len(daily_stats)} days of operational data")

    print("[5/6] Generating queue management data...")
    queues = generate_queue_data(orders)
    print(f"      Generated queue data for {len(queues)} time slots")

    print("[6/6] Generating inventory and revenue data...")
    inventory = generate_inventory_data(menu)
    revenue = generate_revenue_summary(daily_stats)
    print(f"      Generated inventory data for {len(inventory)} items")
    print(f"      Total Revenue: Rs. {revenue['total_revenue']:,.2f}")

    # Save data
    data = {
        "students": students,
        "menu": menu,
        "orders": orders,
        "daily_statistics": daily_stats,
        "queue_data": queues,
        "inventory": inventory,
        "revenue_summary": revenue,
        "summary": {
            "total_students": len(students),
            "total_menu_items": len(menu),
            "total_orders": len(orders),
            "total_days_tracked": len(daily_stats),
            "total_queue_slots": len(queues),
            "total_inventory_items": len(inventory),
            "categories": list(FOOD_CATEGORIES.keys()),
            "departments": DEPARTMENTS,
            "order_statuses": ORDER_STATUSES,
            "payment_methods": PAYMENT_METHODS,
            "pickup_methods": PICKUP_METHODS,
            "total_revenue": revenue["total_revenue"],
            "avg_daily_revenue": revenue["avg_daily_revenue"]
        }
    }

    output_path = "/home/ubuntu/project/canteen_system/canteen_data.json"
    with open(output_path, 'w') as f:
        json.dump(data, f, indent=2)
    print(f"\nData saved to: {output_path}")

    # Print summary
    print("\n" + "=" * 60)
    print("DATA GENERATION SUMMARY")
    print("=" * 60)
    print(f"  Students:         {len(students)}")
    print(f"  Menu Items:       {len(menu)}")
    print(f"  Orders:           {len(orders)}")
    print(f"  Days Tracked:     {len(daily_stats)}")
    print(f"  Queue Slots:      {len(queues)}")
    print(f"  Inventory Items:  {len(inventory)}")
    print(f"  Total Revenue:    Rs. {revenue['total_revenue']:,.2f}")
    print(f"  Avg Daily Revenue: Rs. {revenue['avg_daily_revenue']:,.2f}")
    print(f"  Avg Orders/Day:   {revenue['avg_orders_per_day']}")
    print("=" * 60)

    return data

if __name__ == "__main__":
    run_data_generation()
