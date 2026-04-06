import random
from datetime import datetime

# --- GYM CONFIG ---
GYM_ZONES = {
    "Free Weights": {"capacity": 15, "icon": "🏋️"},
    "Cardio Zone": {"capacity": 10, "icon": "🏃"},
    "Machine Area": {"capacity": 20, "icon": "🤖"},
    "Squat Racks": {"capacity": 4, "icon": "📐"}
}

def get_zone_occupancy():
    """Simulates real-time congestion per zone."""
    hour = datetime.now().hour
    # Peak hours: 6-9 AM and 5-10 PM
    is_peak = (6 <= hour <= 9) or (17 <= hour <= 22)
    
    zone_data = []
    for zone, info in GYM_ZONES.items():
        load = random.uniform(0.7, 0.95) if is_peak else random.uniform(0.2, 0.5)
        wait_time = int(load * 15) if load > 0.7 else 0
        zone_data.append({
            "Zone": zone,
            "Icon": info["icon"],
            "Occupancy": int(load * 100),
            "Wait Time": wait_time
        })
    return zone_data

def get_protein_match(day, meal_type, mess_archive):
    """Checks if the upcoming mess meal is high-protein."""
    meal_name = mess_archive.get(day, {}).get(meal_type, "")
    high_protein_keywords = ["Chicken", "Paneer", "Egg", "Dal Makhani", "Soya", "Chana"]
    
    is_high_protein = any(word in meal_name for word in high_protein_keywords)
    return is_high_protein, meal_name

def get_active_spotters():
    """Simulates active students willing to spot."""
    names = ["Aman", "Priya", "Ishaan", "Siddharth", "Ananya"]
    return random.sample(names, random.randint(1, 3))