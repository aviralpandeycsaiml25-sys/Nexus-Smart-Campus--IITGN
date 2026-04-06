import string
import pandas as pd
import joblib
from datetime import datetime
from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
import random

import mess_system as ms
import laundry_engine as le
import gym_engine as ge

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Load Models
try:
    model = joblib.load('occupancy_model.pkl')
    le_loc = joblib.load('location_encoder.pkl')
    all_locations = sorted(le_loc.classes_.tolist())
except Exception as e:
    print(f"Error loading model: {e}")
    model = None
    le_loc = None
    all_locations = []

class OccupancyRequest(BaseModel):
    location: str
    hour: int
    day: str

@app.post("/api/occupancy")
def get_occupancy(req: OccupancyRequest):
    if not model:
        return {"error": "Model not loaded"}
    day_map = {"Monday":0, "Tuesday":1, "Wednesday":2, "Thursday":3, "Friday":4, "Saturday":5, "Saturday":5, "Sunday":6}
    try:
        loc_id = le_loc.transform([req.location])[0]
    except Exception:
        loc_id = 0
    input_data = pd.DataFrame([[req.hour, day_map[req.day], loc_id]], columns=['hour', 'day', 'location_id'])
    prediction = model.predict(input_data)[0]
    return {"occupancy": int(prediction)}

@app.get("/api/mess/{day}/{meal_type}")
def get_mess(day: str, meal_type: str):
    meal_info = ms.get_meal_info(day, meal_type)
    appeal = ms.MESS_ARCHIVE.get(day, {}).get("Appeal", 5)
    rsvps = 400
    optimized = ms.calculate_optimized_prep(rsvps, appeal)
    is_open = ms.check_deadline(meal_type)
    return {
        "meal": meal_info,
        "appeal": appeal,
        "optimized_prep": optimized,
        "rsvp_open": is_open
    }

@app.get("/api/laundry/{hostel}")
def get_laundry(hostel: str):
    current_hour = datetime.now().hour
    busy_score = le.get_live_status(hostel, current_hour)
    advice_text, status_type = le.get_smart_advice(busy_score)
    machines = le.get_machine_states(hostel)
    return {
        "busy_score": busy_score,
        "advice": advice_text,
        "status_type": status_type,
        "machines": machines
    }

@app.get("/api/gym")
def get_gym():
    zones = ge.get_zone_occupancy()
    spotters = ge.get_active_spotters()
    current_day = datetime.now().strftime("%A")
    meal_to_check = "Lunch" if datetime.now().hour < 16 else "Dinner"
    is_pro, meal = ge.get_protein_match(current_day, meal_to_check, ms.MESS_ARCHIVE)
    return {
        "zones": zones,
        "spotters": spotters,
        "recovery_meal": meal,
        "is_high_protein": is_pro
    }

class RouteRequest(BaseModel):
    start_node: str
    end_node: str

@app.post("/api/guardian/route")
def get_route(req: RouteRequest):
    coord_db = {
        "Library": [23.2104, 72.6848],
        "Academic_Block_1": [23.2112, 72.6841],
        "Academic_Block_2": [23.2115, 72.6852],
        "Mess": [23.2100, 72.6855],
        "Gym": [23.2090, 72.6860],
        "Hostel_Aibaan": [23.2085, 72.6840],
        "Sports_Complex": [23.2088, 72.6875]
    }
    s_lat_lng = coord_db.get(req.start_node, [23.2104, 72.6848])
    e_lat_lng = coord_db.get(req.end_node, [23.2115, 72.6852])
    route_id = len(req.start_node) + len(req.end_node)
    random.seed(route_id)
    lumi_val = random.randint(70, 98)
    social_val = random.randint(40, 90)
    return {
        "start": s_lat_lng,
        "end": e_lat_lng,
        "lumi_val": lumi_val,
        "social_val": social_val
    }

@app.get("/api/locations")
def get_locations():
    return {"locations": all_locations}

@app.get("/api/hostels")
def get_hostels():
    return {"hostels": list(le.HOSTEL_CAPACITY.keys())}
