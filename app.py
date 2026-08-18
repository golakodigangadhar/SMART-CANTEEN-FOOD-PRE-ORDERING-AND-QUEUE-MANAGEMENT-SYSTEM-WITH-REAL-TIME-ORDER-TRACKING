"""
Main Application Orchestrator - Smart Canteen Food Pre-Ordering and Queue Management System
Ties together data generation, order processing, queue management, and visualization.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from data_generator import run_data_generation
from order_queue_engine import run_engine_analysis
from visualization import generate_all_visualizations


def main():
    print("=" * 70)
    print("  SMART CANTEEN FOOD PRE-ORDERING AND QUEUE MANAGEMENT SYSTEM")
    print("  WITH REAL-TIME ORDER TRACKING")
    print("  Complete System Pipeline Execution")
    print("=" * 70)

    # Step 1: Data Generation
    print("\n" + "=" * 70)
    print("STEP 1: DATA GENERATION")
    print("=" * 70)
    data = run_data_generation()

    # Step 2: Order Processing and Queue Management
    print("\n" + "=" * 70)
    print("STEP 2: ORDER PROCESSING AND QUEUE MANAGEMENT")
    print("=" * 70)
    results = run_engine_analysis(data)

    # Step 3: Visualization
    print("\n" + "=" * 70)
    print("STEP 3: VISUALIZATION GENERATION")
    print("=" * 70)
    generate_all_visualizations()

    # Final Summary
    print("\n" + "=" * 70)
    print("SYSTEM EXECUTION COMPLETE - FINAL SUMMARY")
    print("=" * 70)
    print(f"  Total Students:          {data['summary']['total_students']}")
    print(f"  Total Menu Items:        {data['summary']['total_menu_items']}")
    print(f"  Total Orders:            {data['summary']['total_orders']}")
    print(f"  Days Tracked:            {data['summary']['total_days_tracked']}")
    print(f"  Total Revenue:           Rs. {data['summary']['total_revenue']:,.2f}")
    print(f"  Avg Daily Revenue:       Rs. {data['summary']['avg_daily_revenue']:,.2f}")
    print(f"  Queue Slots:             {results['queue_metrics']['total_time_slots']}")
    print(f"  Avg Wait Time:           {results['queue_metrics']['avg_wait_time']} min")
    print(f"  Queue Completion Rate:   {results['queue_metrics']['completion_rate']}%")
    print(f"  Inventory Alerts:        {len(results['inventory_alerts'])}")
    print(f"  Customer Avg Rating:     {results['feedback_analysis'].get('avg_rating', 'N/A')}")
    print(f"  Visualizations Generated: 14")
    print("=" * 70)


if __name__ == "__main__":
    main()
