import networkx as nx

def get_safest_path(start_node, end_node):
    # 1. Create the Graph
    G = nx.Graph()

    # 2. Add edges with 'Safety Weights'
    # High 'lumi' (9) = Low 'Weight' (Easy for algorithm to pick)
    # Low 'lumi' (2) = High 'Weight' (Algorithm avoids it)
    edges = [
        ('Aibaan', 'Mess_1', {'dist': 100, 'lumi': 9}),
        ('Mess_1', 'Library', {'dist': 300, 'lumi': 8}),
        ('Aibaan', 'Library', {'dist': 250, 'lumi': 2}), # Short but DARK!
    ]

    for u, v, data in edges:
        # The 'Secret Sauce' Formula:
        # If light is low (2), weight becomes high (1/2 = 0.5)
        # If light is high (9), weight becomes low (1/9 = 0.11)
        safety_weight = data['dist'] * (1 / data['lumi'])
        G.add_edge(u, v, weight=safety_weight)

    # 3. Find the path
    path = nx.shortest_path(G, source=start_node, target=end_node, weight='weight')
    return path

print(f"Calculated Safest Path: {get_safest_path('Aibaan', 'Library')}")