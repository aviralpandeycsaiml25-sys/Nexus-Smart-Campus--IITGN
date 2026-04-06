import pandas as pd
from datetime import datetime, timedelta

# 1. The Campus "Menu & Appeal" Database
# Appeal: 1 (Lauki) to 10 (Paneer/Chicken)
MESS_ARCHIVE = {
    "Monday": {"Lunch": "Rajma Chawal", "Dinner": "Paneer Butter Masala", "Appeal": 9},
    "Tuesday": {"Lunch": "Kadhi Pakoda", "Dinner": "Aloo Gobhi", "Appeal": 5},
    "Wednesday": {"Lunch": "Chole Bhature", "Dinner": "Chicken Curry", "Appeal": 10},
    "Thursday": {"Lunch": "Mix Veg", "Dinner": "Lauki Kofta", "Appeal": 2},
    "Friday": {"Lunch": "Dal Makhani", "Dinner": "Special Thali", "Appeal": 8},
    "Saturday": {"Lunch": "Aloo Poori", "Dinner": "Veg Biryani", "Appeal": 7},
    "Sunday": {"Lunch": "Masala Dosa", "Dinner": "Special Fried Rice", "Appeal": 8},
}

def get_meal_info(day, meal_type):
    return MESS_ARCHIVE.get(day, {}).get(meal_type, "Standard Meal")

def calculate_optimized_prep(rsvp_count, appeal_score):
    """
    The 'Ghost Factor' Logic:
    If food is high appeal (10), 95% of RSVPs show up.
    If food is low appeal (2), only 70% of RSVPs show up (they go to Tea Post!).
    """
    ghost_factor = 0.7 + (appeal_score / 10) * 0.25 
    predicted_attendance = rsvp_count * ghost_factor
    return int(predicted_attendance)

def check_deadline(meal_type):
    # Deadlines: Lunch (11 AM), Dinner (6 PM)
    deadlines = {"Lunch": 11, "Dinner": 18}
    current_hour = datetime.now().hour
    return current_hour < deadlines[meal_type]