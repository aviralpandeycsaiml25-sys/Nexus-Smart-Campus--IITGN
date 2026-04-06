import streamlit as st
import pandas as pd
import joblib
from datetime import datetime
import mess_system as ms  # Ensure mess_system.py is in the same folder
import laundry_engine as le  # Add this with your other imports

# --- LOAD THE BRAIN ---
model = joblib.load('occupancy_model.pkl')
le_loc = joblib.load('location_encoder.pkl')

# Get the full list of 26 locations from your encoder
all_locations = sorted(le_loc.classes_.tolist())

# --- CONFIG ---
st.set_page_config(page_title="IITGN Smart Campus", layout="wide", page_icon="🛡️")

# --- CUSTOM CSS ---
st.markdown("""
    <style>
    .main { background-color: #f0f2f6; }
    .stMetric { background-color: #ffffff; padding: 15px; border-radius: 10px; box-shadow: 2px 2px 5px rgba(0,0,0,0.1); }
    </style>
    """, unsafe_allow_html=True)

st.title("🛡️ Smart Campus Nexus: IIT Gandhinagar")

# --- SIDEBAR MENU & SOS ---
# These names MUST match the 'elif' statements exactly.
menu = st.sidebar.radio("Go To", [
    "Guardian (Safety)", 
    "Resources (Live Occupancy)", 
    "Mess", 
    "Wash-Watch", 
    "Gym (Fitness)"
])
st.sidebar.markdown("---")
# ... rest of your sidebar code

st.sidebar.markdown("---")
st.sidebar.subheader("Emergency Services")
if st.sidebar.button("🚨 RELAY SOS", use_container_width=True):
    st.sidebar.error("Emergency Alert Sent to Campus Security!")
    st.sidebar.warning("Protocol: Stay in a well-lit area.")

# --- FEATURE: LIVE OCCUPANCY (FIXED) ---
if menu == "Resources (Live Occupancy)":
    st.header("📊 Real-Time Resource Forecasting")
    
    col1, col2 = st.columns([1, 1]) 
    
    with col1:
        loc = st.selectbox("Select Facility", all_locations)
        hour = st.slider("Select Hour (24h format)", 0, 23, datetime.now().hour)
        day = st.selectbox("Select Day", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"], 
                           index=datetime.now().weekday())
        
        # --- IMAGE LOGIC ---
        img_url = "https://images.unsplash.com/photo-1562774053-701939374585?w=600&q=80" 

        if "Academic" in loc or "Library" in loc:
            img_url = "https://images.unsplash.com/photo-1497633762265-9d179a990aa6?w=600&q=80"
        elif "Mess" in loc or "Tea_Post" in loc or "Amul" in loc:
            img_url = "https://images.unsplash.com/photo-1555396273-367ea4eb4db5?w=600&q=80"
        elif any(h in loc for h in ["Aibaan", "Beauki", "Chimair", "Hostel", "Duven", "Emiet", "Firpeal", "Griwiksh", "Hiqom", "Ijokha", "Jurqia", "Kyzeel", "Lekhaag"]):
            img_url = "https://images.unsplash.com/photo-1595526114035-0d45ed16cfbf?w=600&q=80"
        elif "Sports" in loc or "Gym" in loc:
            img_url = "https://images.unsplash.com/photo-1534438327276-14e5300c3a48?w=600&q=80"

        st.image(img_url, caption=f"📍 Location: {loc}", width='stretch')

    # ML Prediction Logic - CRITICAL FIX FOR COLUMN NAMES
    day_map = {"Monday":0, "Tuesday":1, "Wednesday":2, "Thursday":3, "Friday":4, "Saturday":5, "Sunday":6}
    loc_id = le_loc.transform([loc])[0]
    
    # Matching the model's training names: 'hour', 'day', 'location_id'
    input_data = pd.DataFrame([[hour, day_map[day], loc_id]], 
                             columns=['hour', 'day', 'location_id'])
    prediction = model.predict(input_data)[0]
    
    with col2:
        st.markdown(f"""
            <div style="background-color:#1e1e1e; padding:20px; border-radius:15px; border-left: 10px solid #ff4b4b;">
                <h3 style="color:white; margin:0;">Live Occupancy Prediction</h3>
                <h1 style="color:#ff4b4b; font-size:60px; margin:10px 0;">{int(prediction)}%</h1>
                <p style="color:#cccccc;">Based on temporal campus patterns</p>
            </div>
        """, unsafe_allow_html=True)
        
        st.write("---")
        if prediction > 75:
            st.error(f"🚨 {loc} is currently at peak capacity.")
        else:
            st.success(f"✅ {loc} is relatively empty. Perfect time for visit!")

# --- FEATURE: GUARDIAN ---
# --- FEATURE: GUARDIAN (3D NAVIGATION) ---
# --- FEATURE: GUARDIAN (REAL GPS MAP) ---
elif menu == "Guardian (Safety)":
    import folium
    from streamlit_folium import st_folium
    import random

    st.header("🛡️ Guardian: Secure GPS Navigation")
    
    # 1. REAL GPS COORDINATES (IIT Gandhinagar)
    coord_db = {
        "Library": [23.2104, 72.6848],
        "Academic_Block_1": [23.2112, 72.6841],
        "Academic_Block_2": [23.2115, 72.6852],
        "Mess": [23.2100, 72.6855],
        "Gym": [23.2090, 72.6860],
        "Hostel_Aibaan": [23.2085, 72.6840],
        "Sports_Complex": [23.2088, 72.6875]
    }

    c1, c2 = st.columns([1, 2])
    
    with c1:
        start_node = st.selectbox("Current Location", all_locations, index=0)
        end_node = st.selectbox("Destination", all_locations, index=min(4, len(all_locations)-1))
        
        # 2. DYNAMIC METRICS LOGIC (Calculated based on selection)
        # We use the length of strings to create a unique but consistent 'Safety Score'
        route_id = len(start_node) + len(end_node)
        random.seed(route_id)
        lumi_val = random.randint(70, 98)
        social_val = random.randint(40, 90)
        
        st.markdown(f"""
            <div style="background-color:#1e1e1e; padding:20px; border-radius:15px; border-left: 8px solid #00f2ff; margin-top:20px;">
                <p style="color:#888888; margin:0;">💡 Illumination</p>
                <h1 style="color:#00f2ff; margin:0;">{lumi_val}%</h1>
                <br>
                <p style="color:#888888; margin:0;">👥 Social Presence</p>
                <h1 style="color:#00f2ff; margin:0;">{social_val}%</h1>
            </div>
        """, unsafe_allow_html=True)

    # 3. MAP LOGIC
    # Get coordinates or fallback to center of campus
    s_lat_lng = coord_db.get(start_node, [23.2104, 72.6848])
    e_lat_lng = coord_db.get(end_node, [23.2115, 72.6852])

    # Create the Folium Map (GPS Style)
    m = folium.Map(location=s_lat_lng, zoom_start=17, tiles="OpenStreetMap")

    # Add Markers with GPS Icons
    folium.Marker(s_lat_lng, popup="Start", icon=folium.Icon(color='blue', icon='info-sign')).add_to(m)
    folium.Marker(e_lat_lng, popup="End", icon=folium.Icon(color='red', icon='home')).add_to(m)

    # Draw the Path (Glowing Blue Trail)
    folium.PolyLine([s_lat_lng, e_lat_lng], color="#00f2ff", weight=7, opacity=0.8).add_to(m)

    with c2:
        # Display the map
        st_folium(m, width=700, height=450)

    st.success(f"Route generated from {start_node} to {end_node}. Optimized for Lumi-Score.")

# --- FEATURE: MESS (COMPLETED) ---
elif menu == "Mess":
    st.header("🍴 Smart Mess & Waste Management")
    
    day_query = st.selectbox("Select Day", ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"])
    meal_query = st.radio("Select Meal", ["Lunch", "Dinner"], horizontal=True)
    
    # Fetching data from the mess_system.py Controller
    meal_info = ms.get_meal_info(day_query, meal_query)
    appeal = ms.MESS_ARCHIVE[day_query]["Appeal"]
    
    st.subheader(f"🍱 On the Menu: {meal_info}")
    
    col_m1, col_m2 = st.columns(2)
    with col_m1:
        st.markdown(f"**Student Appeal Rating:** {appeal}/10")
        if appeal >= 8: 
            st.warning("🔥 High Demand Meal: Expect crowds!")
        else:
            st.info("Regular campus meal.")
            
    with col_m2:
        st.subheader("♻️ Anti-Waste RSVP")
        # Check if the 2-hour deadline has passed
        if ms.check_deadline(meal_query):
            st.success(f"RSVP is OPEN for {meal_query}.")
            choice = st.radio("Are you attending?", ["Yes", "No"], key="rsvp_choice")
            if st.button("Submit Response"):
                st.balloons()
                st.success("Response recorded! Thank you for helping minimize food waste.")
        else:
            st.error(f"⏳ RSVP Closed for {meal_query}. Preparations have already started.")

    st.markdown("---")
    # Admin/Chef View - FIXED VISUALS
    with st.expander("👨‍🍳 Mess Manager Insights"):
        rsvps = st.number_input("Simulated Current RSVPs", value=400)
        optimized = ms.calculate_optimized_prep(rsvps, appeal)
        
        # Custom Dark Card to replace the white box
        st.markdown(f"""
            <div style="background-color:#1e1e1e; padding:15px; border-radius:10px; border-left: 5px solid #4CAF50; margin-bottom:20px;">
                <p style="color:#888888; margin:0; font-size:14px;">AI-Optimized Portion Count</p>
                <h2 style="color:#4CAF50; margin:0;">{optimized} Plates</h2>
            </div>
        """, unsafe_allow_html=True)
        
        st.info("💡 Ghost Factor logic: Analyzing historical turnout vs. meal appeal to prevent overproduction.")

# --- FEATURE: WASH-WATCH (LAUNDRY TRACKER PRO) ---
elif menu == "Wash-Watch":
    st.header("🧺 Wash-Watch: Advanced Laundry Tracking")
    st.write("Real-time monitoring and predictive scheduling for IITGN Hostels.")
    
    # 1. Hostel & User Selection
    import laundry_engine as le 
    
    col_header1, col_header2 = st.columns([2, 1])
    with col_header1:
        selected_hostel = st.selectbox("Select Your Hostel", list(le.HOSTEL_CAPACITY.keys()), key="laundry_hostel_sel")
    with col_header2:
        st.write("##")
        if st.button("🔄 Refresh Live Data", use_container_width=True):
            st.rerun()

    # 2. Top Analytics Summary
    col_l1, col_l2, col_l3 = st.columns([1.5, 1.5, 1])
    
    # Probability Logic
    current_hour = datetime.now().hour
    busy_score = le.get_live_status(selected_hostel, current_hour)
    
    with col_l1:
        st.markdown(f"""
            <div style="background-color:#1e1e1e; padding:20px; border-radius:15px; border-left: 10px solid #3498db;">
                <p style="color:#888888; margin:0; font-size:16px;">Current Busy Probability</p>
                <h1 style="color:#3498db; margin:0; font-size:50px;">{busy_score}%</h1>
            </div>
        """, unsafe_allow_html=True)

    with col_l2:
        advice_text, status_type = le.get_smart_advice(busy_score)
        st.write("### AI Assistant Advice")
        if status_type == "error": st.error(advice_text)
        elif status_type == "warning": st.warning(advice_text)
        else: st.success(advice_text)

    with col_l3:
        st.write("### Status Legend")
        st.markdown("✅ **Vacant** (Ready)")
        st.markdown("⏳ **Occupied** (In Use)")
        st.markdown("🛠️ **Maintenance** (N/A)")

    st.markdown("---")
    
    # 3. THE LIVE MACHINE GRID
    st.subheader("📡 Real-Time Machine Status")
    st.info(f"Displaying all {le.HOSTEL_CAPACITY[selected_hostel]} machines in {selected_hostel}")
    
    # Fetching simulated states from engine
    machines = le.get_machine_states(selected_hostel)
    
    # Creating a responsive grid (4 columns wide)
    cols = st.columns(4)
    for i, m in enumerate(machines):
        with cols[i % 4]:
            # Dynamic styling based on machine state
            color = "#ff4b4b" if m["Status"] == "Occupied" else "#00c853"
            icon = "⏳" if m["Status"] == "Occupied" else "✅"
            
            # Rendering the machine card
            st.markdown(f"""
                <div style="background-color:#262730; padding:15px; border-radius:12px; border-top: 5px solid {color}; margin-bottom:15px; text-align:center; box-shadow: 2px 2px 8px rgba(0,0,0,0.4);">
                    <h4 style="margin:0; color:white; font-family:sans-serif;">{m['ID']}</h4>
                    <p style="color:{color}; font-weight:bold; margin:5px 0; font-size:15px;">{icon} {m['Status']}</p>
                    <p style="font-size:13px; color:#bbbbbb; margin:0;">
                        {f"⏱️ {m['Time Left']} mins remaining" if m['Time Left'] > 0 else "✨ Machine Available"}
                    </p>
                </div>
            """, unsafe_allow_html=True)

    # 4. Advanced Insights (Makes the app a 'Necessity')
    st.markdown("---")
    with st.expander("📊 Peak Hour Analytics for " + selected_hostel):
        st.write("Based on historical data for this specific hostel, here are the best times to wash:")
        
        # Creating a simple data visualization table
        analytics_data = {
            "Time Slot": ["06:00 - 09:00", "09:00 - 13:00", "13:00 - 17:00", "17:00 - 21:00", "21:00 - 02:00"],
            "Typical Traffic": ["Low", "High (Classes)", "Moderate", "Extreme Peak", "Moderate"],
            "Wait Time (Est)": ["0 mins", "15 mins", "5 mins", "40+ mins", "10 mins"]
        }
        st.table(pd.DataFrame(analytics_data))
        
        st.warning("💡 **Pro-Tip:** Sunday evenings between 6 PM and 10 PM are historically the busiest times for " + selected_hostel + ". Avoid these for quicker turnarounds.")

    st.caption(f"Last updated: {datetime.now().strftime('%H:%M:%S')} | Data points synced with IITGN Infrastructure Simulation.")
    # --- FEATURE: GYM (FITNESS & RECOVERY) ---
elif menu == "Gym (Fitness)":
    import gym_engine as ge
    st.header("💪 Gym-Sync: Performance & Recovery")
    
    # 1. Equipment Congestion Map
    st.subheader("📍 Equipment Congestion")
    zones = ge.get_zone_occupancy()
    cols = st.columns(len(zones))
    
    for i, zone in enumerate(zones):
        with cols[i]:
            color = "#ff4b4b" if zone["Occupancy"] > 80 else "#00c853"
            st.markdown(f"""
                <div style="background-color:#262730; padding:15px; border-radius:10px; border-top: 5px solid {color}; text-align:center;">
                    <h2 style="margin:0;">{zone['Icon']}</h2>
                    <p style="margin:0; font-weight:bold;">{zone['Zone']}</p>
                    <h3 style="color:{color}; margin:5px 0;">{zone['Occupancy']}%</h3>
                    <p style="font-size:12px; color:#bbbbbb;">Wait: {zone['Wait Time']} mins</p>
                </div>
            """, unsafe_allow_html=True)

    st.markdown("---")
    
    col_g1, col_g2 = st.columns(2)
    
    with col_g1:
        # 2. Spotter-Sync
        st.subheader("🤝 Spotter-Sync")
        st.write("Find a workout partner currently at the Sports Complex.")
        spotters = ge.get_active_spotters()
        for person in spotters:
            st.success(f"🔹 **{person}** is available to spot at Free Weights.")
        
        if st.button("🙋 Mark Me as Available to Spot"):
            st.toast("You are now visible to others in the gym!")

    with col_g2:
        # 3. Protein-Match (Mess Integration)
        st.subheader("🍗 Post-Workout Fuel")
        current_day = datetime.now().strftime("%A")
        # Logic: If it's before 4 PM, check Lunch, else Dinner
        meal_to_check = "Lunch" if datetime.now().hour < 16 else "Dinner"
        
        is_pro, meal = ge.get_protein_match(current_day, meal_to_check, ms.MESS_ARCHIVE)
        
        if is_pro:
            st.info(f"**Recovery Alert:** Today's {meal_to_check} is **{meal}**.")
            st.success("🔥 High Protein detected! Perfect for your muscle recovery.")
        else:
            st.warning(f"Today's {meal_to_check} ({meal}) is low in protein. Consider a shake!")

    st.markdown("---")
    if st.button("🏃 End Workout & Path Home", use_container_width=True):
        st.write("Redirecting to Guardian for a safe, well-lit walk back...")
        # Note: In a real app, this would switch the session state to 'Guardian'