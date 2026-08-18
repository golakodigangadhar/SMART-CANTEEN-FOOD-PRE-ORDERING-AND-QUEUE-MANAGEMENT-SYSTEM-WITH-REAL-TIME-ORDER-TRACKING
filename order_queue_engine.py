"""
Order Processing and Queue Management Engine
Handles order processing, queue scheduling, real-time tracking, and smart queue optimization.
"""

import random
import hashlib
from collections import defaultdict

random.seed(42)


class OrderProcessor:
    """Processes and manages food orders"""

    def __init__(self, menu_data, orders_data):
        self.menu = {item["item_id"]: item for item in menu_data}
        self.orders = orders_data
        self.processed_orders = []
        self.order_statistics = {}

    def process_orders(self):
        """Process all orders and generate statistics"""
        status_counts = defaultdict(int)
        department_counts = defaultdict(int)
        meal_type_counts = defaultdict(int)
        payment_method_counts = defaultdict(int)
        pickup_method_counts = defaultdict(int)
        order_amounts = []

        for order in self.orders:
            status_counts[order["status"]] += 1
            department_counts[order["department"]] += 1
            meal_type_counts[order["meal_type"]] += 1
            payment_method_counts[order["payment_method"]] += 1
            pickup_method_counts[order["pickup_method"]] += 1
            order_amounts.append(order["total_amount"])

        self.order_statistics = {
            "status_distribution": dict(status_counts),
            "department_wise_orders": dict(department_counts),
            "meal_type_distribution": dict(meal_type_counts),
            "payment_method_distribution": dict(payment_method_counts),
            "pickup_method_distribution": dict(pickup_method_counts),
            "total_orders": len(self.orders),
            "avg_order_amount": round(sum(order_amounts) / len(order_amounts), 2) if order_amounts else 0,
            "min_order_amount": min(order_amounts) if order_amounts else 0,
            "max_order_amount": max(order_amounts) if order_amounts else 0,
            "total_revenue": sum(order_amounts),
            "completed_percentage": round(status_counts.get("Completed", 0) / len(self.orders) * 100, 2) if self.orders else 0,
            "cancelled_percentage": round(status_counts.get("Cancelled", 0) / len(self.orders) * 100, 2) if self.orders else 0,
            "avg_delivery_time": round(sum(o["actual_delivery_min"] for o in self.orders) / len(self.orders), 1) if self.orders else 0
        }

        return self.order_statistics

    def get_top_items(self, top_n=10):
        """Get top selling items"""
        item_counts = defaultdict(lambda: {"count": 0, "revenue": 0, "name": ""})
        for order in self.orders:
            for item in order["items"]:
                item_counts[item["item_id"]]["count"] += item["quantity"]
                item_counts[item["item_id"]]["revenue"] += item["price"] * item["quantity"]
                item_counts[item["item_id"]]["name"] = item["name"]

        sorted_items = sorted(item_counts.items(), key=lambda x: x[1]["count"], reverse=True)
        return [{"rank": i+1, **v} for i, (k, v) in enumerate(sorted_items[:top_n])]

    def get_hourly_distribution(self):
        """Get order distribution by hour"""
        hourly = defaultdict(lambda: {"orders": 0, "revenue": 0, "avg_delivery": 0})
        for order in self.orders:
            hour = int(order["order_time"].split(":")[0])
            hourly[hour]["orders"] += 1
            hourly[hour]["revenue"] += order["total_amount"]
            hourly[hour]["avg_delivery"] += order["actual_delivery_min"]

        for hour in hourly:
            if hourly[hour]["orders"] > 0:
                hourly[hour]["avg_delivery"] /= hourly[hour]["orders"]

        return dict(hourly)

    def get_feedback_analysis(self):
        """Analyze customer feedback and ratings"""
        rated = [o for o in self.orders if o["rating_given"] is not None]
        if not rated:
            return {}

        ratings = [o["rating_given"] for o in rated]
        feedback_counts = defaultdict(int)
        for o in rated:
            if o["feedback"]:
                feedback_counts[o["feedback"]] += 1

        return {
            "total_ratings": len(rated),
            "avg_rating": round(sum(ratings) / len(ratings), 2),
            "min_rating": min(ratings),
            "max_rating": max(ratings),
            "rating_distribution": {
                "5_stars": len([r for r in ratings if r >= 4.5]),
                "4_stars": len([r for r in ratings if 3.5 <= r < 4.5]),
                "3_stars": len([r for r in ratings if 2.5 <= r < 3.5]),
                "below_3": len([r for r in ratings if r < 2.5])
            },
            "feedback_summary": dict(feedback_counts)
        }


class QueueManager:
    """Manages digital queue and scheduling"""

    def __init__(self, orders_data, queue_data):
        self.orders = orders_data
        self.queue_data = queue_data
        self.queue_metrics = {}

    def analyze_queues(self):
        """Analyze queue patterns and generate metrics"""
        total_orders = sum(q["total_orders"] for q in self.queue_data)
        peak_slots = [q for q in self.queue_data if q["peak_indicator"] == "PEAK"]
        normal_slots = [q for q in self.queue_data if q["peak_indicator"] == "NORMAL"]

        self.queue_metrics = {
            "total_queue_orders": total_orders,
            "total_time_slots": len(self.queue_data),
            "peak_slots": len(peak_slots),
            "normal_slots": len(normal_slots),
            "avg_queue_length": round(sum(q["avg_queue_length"] for q in self.queue_data) / len(self.queue_data), 1) if self.queue_data else 0,
            "max_queue_length": max(q["max_queue_length"] for q in self.queue_data) if self.queue_data else 0,
            "avg_wait_time": round(sum(q["avg_wait_time_min"] for q in self.queue_data) / len(self.queue_data), 1) if self.queue_data else 0,
            "total_completed": sum(q["orders_completed"] for q in self.queue_data),
            "peak_slot_data": peak_slots,
            "completion_rate": round(sum(q["orders_completed"] for q in self.queue_data) / total_orders * 100, 2) if total_orders > 0 else 0
        }

        return self.queue_metrics

    def optimize_queue(self):
        """Simulate queue optimization with pre-ordering system"""
        optimization_results = []
        for slot in self.queue_data:
            reduction = round(random.uniform(0.25, 0.55), 2)
            optimization_results.append({
                "time_slot": slot["time_slot"],
                "original_queue_length": slot["avg_queue_length"],
                "optimized_queue_length": int(slot["avg_queue_length"] * (1 - reduction)),
                "reduction_percentage": round(reduction * 100, 1),
                "original_wait_time": slot["avg_wait_time_min"],
                "optimized_wait_time": round(slot["avg_wait_time_min"] * (1 - reduction * 0.8), 1),
                "peak_indicator": slot["peak_indicator"]
            })
        return optimization_results

    def get_order_tracking_data(self):
        """Generate real-time order tracking simulation data"""
        tracking_data = []
        for order in self.orders[:50]:  # Track first 50 orders
            stages = ["Order Placed", "Order Confirmed", "Preparing", "Ready for Pickup", "Completed"]
            current_stage_idx = random.randint(0, len(stages) - 1)

            stage_times = []
            for i in range(current_stage_idx + 1):
                stage_times.append({
                    "stage": stages[i],
                    "timestamp": f"2025-07-{random.randint(1,30):02d}T{random.randint(8,16):02d}:{random.randint(0,59):02d}:{random.randint(0,59):02d}",
                    "completed": i == current_stage_idx
                })

            tracking_data.append({
                "order_id": order["order_id"],
                "student_id": order["student_id"],
                "student_name": order["student_name"],
                "current_stage": stages[current_stage_idx],
                "stage_progress": round((current_stage_idx + 1) / len(stages) * 100, 1),
                "stages": stage_times,
                "estimated_ready_time": f"{int(order['order_time'].split(':')[0]) + random.randint(1,3):02d}:{random.randint(0,59):02d}",
                "notification_sent": current_stage_idx >= 3
            })

        return tracking_data


class InventoryTracker:
    """Tracks food inventory and generates alerts"""

    def __init__(self, inventory_data):
        self.inventory = inventory_data
        self.alerts = []

    def generate_alerts(self):
        """Generate inventory alerts"""
        for item in self.inventory:
            if item["stock_status"] == "Out of Stock":
                self.alerts.append({
                    "alert_id": f"ALERT{len(self.alerts)+1:03d}",
                    "item_id": item["item_id"],
                    "item_name": item["item_name"],
                    "alert_type": "CRITICAL",
                    "message": f"{item['item_name']} is completely out of stock. Immediate replenishment required.",
                    "remaining_stock": item["remaining_stock"],
                    "daily_demand": item["total_orders"],
                    "priority": "HIGH"
                })
            elif item["stock_status"] == "Low Stock":
                self.alerts.append({
                    "alert_id": f"ALERT{len(self.alerts)+1:03d}",
                    "item_id": item["item_id"],
                    "item_name": item["item_name"],
                    "alert_type": "WARNING",
                    "message": f"{item['item_name']} stock is low. Reorder recommended.",
                    "remaining_stock": item["remaining_stock"],
                    "daily_demand": item["total_orders"],
                    "priority": "MEDIUM"
                })

        return self.alerts

    def get_category_inventory(self):
        """Get inventory summary by category"""
        category_inv = defaultdict(lambda: {"items": 0, "available": 0, "low_stock": 0, "out_of_stock": 0})
        for item in self.inventory:
            cat = item["category"]
            category_inv[cat]["items"] += 1
            if item["is_available"]:
                category_inv[cat]["available"] += 1
            if item["stock_status"] == "Low Stock":
                category_inv[cat]["low_stock"] += 1
            if item["stock_status"] == "Out of Stock":
                category_inv[cat]["out_of_stock"] += 1

        return dict(category_inv)

    def get_reorder_list(self):
        """Generate reorder list"""
        reorder = [item for item in self.inventory if item["reorder_required"]]
        return [{
            "item_id": item["item_id"],
            "item_name": item["item_name"],
            "category": item["category"],
            "current_stock": item["remaining_stock"],
            "recommended_order": max(30, item["total_orders"]),
            "urgency": "HIGH" if item["remaining_stock"] == 0 else "MEDIUM"
        } for item in reorder]


def run_engine_analysis(data):
    """Main engine analysis function"""
    print("\n" + "=" * 60)
    print("ORDER PROCESSING AND QUEUE MANAGEMENT ENGINE")
    print("=" * 60)

    # Order Processing
    print("\n[1/4] Processing orders...")
    processor = OrderProcessor(data["menu"], data["orders"])
    order_stats = processor.process_orders()
    top_items = processor.get_top_items(10)
    hourly_dist = processor.get_hourly_distribution()
    feedback = processor.get_feedback_analysis()
    print(f"      Total Orders Processed: {order_stats['total_orders']}")
    print(f"      Total Revenue: Rs. {order_stats['total_revenue']:,.2f}")
    print(f"      Avg Order Amount: Rs. {order_stats['avg_order_amount']}")
    print(f"      Completion Rate: {order_stats['completed_percentage']}%")

    # Queue Management
    print("[2/4] Analyzing queue management...")
    queue_mgr = QueueManager(data["orders"], data["queue_data"])
    queue_metrics = queue_mgr.analyze_queues()
    optimization = queue_mgr.optimize_queue()
    tracking = queue_mgr.get_order_tracking_data()
    print(f"      Queue Slots Analyzed: {queue_metrics['total_time_slots']}")
    print(f"      Peak Slots: {queue_metrics['peak_slots']}")
    print(f"      Avg Wait Time: {queue_metrics['avg_wait_time']} min")

    # Inventory Tracking
    print("[3/4] Tracking inventory...")
    tracker = InventoryTracker(data["inventory"])
    alerts = tracker.generate_alerts()
    cat_inv = tracker.get_category_inventory()
    reorder_list = tracker.get_reorder_list()
    print(f"      Inventory Items Tracked: {len(data['inventory'])}")
    print(f"      Alerts Generated: {len(alerts)}")
    print(f"      Reorder Items: {len(reorder_list)}")

    # Save results
    results = {
        "order_statistics": order_stats,
        "top_selling_items": top_items,
        "hourly_distribution": {str(k): v for k, v in hourly_dist.items()},
        "feedback_analysis": feedback,
        "queue_metrics": queue_metrics,
        "queue_optimization": optimization,
        "order_tracking": tracking,
        "inventory_alerts": alerts,
        "category_inventory": {k: v for k, v in cat_inv.items()},
        "reorder_list": reorder_list,
        "revenue_summary": data["revenue_summary"]
    }

    output_path = "/home/ubuntu/project/canteen_system/engine_results.json"
    with open(output_path, 'w') as f:
        import json
        json.dump(results, f, indent=2)
    print(f"\nEngine results saved to: {output_path}")

    # Print summary
    print("\n" + "=" * 60)
    print("ENGINE ANALYSIS SUMMARY")
    print("=" * 60)
    print(f"  Orders Processed:    {order_stats['total_orders']}")
    print(f"  Revenue Generated:   Rs. {order_stats['total_revenue']:,.2f}")
    print(f"  Queue Slots:         {queue_metrics['total_time_slots']}")
    print(f"  Avg Wait Time:       {queue_metrics['avg_wait_time']} min")
    print(f"  Completion Rate:     {queue_metrics['completion_rate']}%")
    print(f"  Alerts Generated:    {len(alerts)}")
    print(f"  Customer Rating:     {feedback.get('avg_rating', 'N/A')}")
    print(f"  Queue Optimization:  {len(optimization)} slots optimized")
    print("=" * 60)

    return results


if __name__ == "__main__":
    import json
    with open("/home/ubuntu/project/canteen_system/canteen_data.json", 'r') as f:
        data = json.load(f)
    run_engine_analysis(data)
