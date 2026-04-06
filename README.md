# Nexus: Smart Campus Ecosystem (IITGN)

**Nexus** is a full-stack digital solution designed to transform a physical campus into a "Smart Campus" by solving friction points for students in Safety, Navigation, and Resource Management.

## 🚀 Key Features
* **Guardian (Safety-First Routing):** Dynamic pathfinding based on campus lighting and security data.
* **Facility Occupancy Forecasting:** Predictive modeling using Random Forest Regressors to forecast crowd density in the Gym and Mess.
* **Wayfinder (Granular Navigation):** A 3D interactive visualization tool built on Graph Theory (Dijkstra’s Algorithm) for precise campus-wide routing.
* **Resource Tracker:** Real-time availability monitoring for laundry and other essential utilities.

## 🛠️ Tech Stack
* **Frontend:** React + Vite, Tailwind CSS, Lucide Icons, Framer Motion.
* **Backend:** Python (FastAPI/Flask), NetworkX for Graph Logic.
* **AI/ML:** Scikit-Learn (Random Forest Regressor), Spatio-Temporal Modeling.
* **Visualization:** Pydeck/Leaflet for 3D spatial mapping.

## 📂 Project Structure
* `navigation_logic.py`: Core routing algorithms using NetworkX.
* `gym_engine.py` & `mess_system.py`: ML engines for occupancy forecasting.
* `frontend/`: Modular React components for the user interface.
* `occupancy_model.pkl`: Pre-trained ML model weights.

---
*Developed by Aviral Pandey as part of a Semester Exchange application for IIT Gandhinagar.*