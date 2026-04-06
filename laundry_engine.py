import random
from datetime import datetime, timedelta

HOSTEL_CAPACITY = {
    "Aibaan": 12, "Beauki": 10, "Chimair": 10, 
    "Duven": 8, "Emiet": 8, "Firpeal": 12, "Lekhaag": 15
}

def get_machine_states(hostel):
    """
    Simulates which machines are occupied and their remaining time.
    """
    total = HOSTEL_CAPACITY.get(hostel, 10)
    hour = datetime.now().hour
    
    # Probability that a machine is busy based on the hour
    busy_chance = 0.8 if (18 <= hour <= 22 or 8 <= hour <= 11) else 0.4
    
    machine_data = []
    for i in range(1, total + 1):
        is_busy = random.random() < busy_chance
        if is_busy:
            # Randomly assign a remaining time from 5 to 60 minutes
            rem_time = random.randint(5, 60)
            status = "Occupied"
        else:
            rem_time = 0
            status = "Vacant"
        
        machine_data.append({"ID": f"M{i}", "Status": status, "Time Left": rem_time})
    
    return machine_data

def get_live_status(hostel, hour):
    # (Keep your existing probability logic here or use it as a summary)
    states = get_machine_states(hostel)
    busy_count = sum(1 for m in states if m["Status"] == "Occupied")
    return int((busy_count / len(states)) * 100)

def get_smart_advice(prob):
    if prob > 85: return "🔴 Critical: Almost all machines are spinning!", "error"
    elif prob > 60: return "🟡 Busy: High traffic, check the timers below.", "warning"
    else: return "🟢 Clear: Plenty of machines available.", "success"