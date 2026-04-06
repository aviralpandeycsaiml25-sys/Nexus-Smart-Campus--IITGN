# Mapping key areas for Dijkstra pathfinding
# Note: In a real app, these coords would be exact Lat/Long from GPS
campus_map = {
    'Academic_Zone': ['Library', 'Academic_Block_1', 'Academic_Block_2', 'Maker_Bhavan'],
    'Hostel_Zone': ['Aibaan', 'Beauki', 'Chimair', 'Duven', 'Emiet', 'Firpeal', 
                    'Griwiksh', 'Hiqom', 'Ijokha', 'Jurqia', 'Kyzeel', 'Lekhaag'],
    'Utility_Zone': ['Mess_1', 'Mess_2', 'Tea_Post', 'Sports_Complex']
}

# Example Edges (You can add more connections as you build the UI)
path_data = [
    {'from': 'Hostel_Zone', 'to': 'Academic_Zone', 'distance': 500, 'lumi': 8},
    {'from': 'Academic_Zone', 'to': 'Tea_Post', 'distance': 300, 'lumi': 9},
    {'from': 'Hostel_Zone', 'to': 'Sports_Complex', 'distance': 700, 'lumi': 5}
]