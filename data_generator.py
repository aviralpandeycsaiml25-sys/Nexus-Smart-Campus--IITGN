import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

def generate_full_campus_data(days=30):
    data = []
    
    # Comprehensive list of IIT GN Locations
    locations = {
        'Academic_Block_1': 'Academic', 'Academic_Block_2': 'Academic', 
        'Academic_Block_3': 'Academic', 'Library': 'Academic',
        'Maker_Bhavan': 'Lab', 'Tinkerers_Lab': 'Lab',
        'Aibaan': 'Hostel', 'Beauki': 'Hostel', 'Chimair': 'Hostel', 
        'Duven': 'Hostel', 'Emiet': 'Hostel', 'Firpeal': 'Hostel',
        'Griwiksh': 'Hostel', 'Hiqom': 'Hostel', 'Ijokha': 'Hostel', 
        'Jurqia': 'Hostel', 'Kyzeel': 'Hostel', 'Lekhaag': 'Hostel',
        'Mess_1': 'Dining', 'Mess_2': 'Dining', 'Canteen_Aradhna': 'Dining',
        'Tea_Post': 'Cafe', 'Amul_Store': 'Cafe',
        'Sports_Complex': 'Sports', 'Gym': 'Sports', 'Research_Park': 'Research'
    }

    start_date = datetime.now() - timedelta(days=days)

    for i in range(days * 24):
        current_time = start_date + timedelta(hours=i)
        hour = current_time.hour
        is_weekend = current_time.weekday() >= 5

        for loc, category in locations.items():
            # Logical Occupancy Simulation
            if category == 'Academic':
                occ = random.randint(70, 95) if 9 <= hour <= 17 and not is_weekend else random.randint(5, 15)
            elif category == 'Hostel':
                occ = random.randint(60, 90) if hour >= 22 or hour <= 7 else random.randint(20, 50)
            elif category == 'Dining':
                # Peaks at Breakfast (8am), Lunch (1pm), Dinner (8pm)
                if hour in [8, 9, 12, 13, 19, 20]:
                    occ = random.randint(80, 100)
                else:
                    occ = random.randint(5, 20)
            elif loc == 'Tea_Post':
                # Tea Post is open until 3 AM and stays busy late
                occ = random.randint(50, 90) if 21 <= hour or hour <= 2 else random.randint(10, 40)
            elif category == 'Sports':
                occ = random.randint(50, 85) if 6 <= hour <= 8 or 17 <= hour <= 21 else random.randint(0, 10)
            else:
                occ = random.randint(10, 60) # Default/Labs

            data.append([current_time, loc, category, hour, current_time.weekday(), occ])

    df = pd.DataFrame(data, columns=['timestamp', 'location', 'category', 'hour', 'day', 'occupancy_pct'])
    df.to_csv('campus_data.csv', index=False)
    print(f"Success! Generated data for {len(locations)} IITGN locations in campus_data.csv")

if __name__ == "__main__":
    generate_full_campus_data()