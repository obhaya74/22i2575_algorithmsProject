import pandas as pd
import json
import os
from distanceCalculator import calculate_distance_km
from itertools import combinations

# Load cleaned Pakistan cities
DATA_PATH = os.path.join('..', 'data', 'pak_cities.csv')
df = pd.read_csv(DATA_PATH)
print("Loaded cities:", len(df))

# Build adjacency list (complete graph)
def build_graph(df):
    adjacency = {city: [] for city in df['city']}
    records = df.to_dict('records')

    for a, b in combinations(records, 2):
        dist = calculate_distance_km(a['latitude'], a['longitude'],
                                     b['latitude'], b['longitude'])
        
        adjacency[a['city']].append((b['city'], dist))
        adjacency[b['city']].append((a['city'], dist))
    
    return adjacency

# Create graph
adj = build_graph(df)

# Save adjacency JSON
OUTPUT_PATH = os.path.join('..', 'data', 'adjacency.json')
with open(OUTPUT_PATH, 'w', encoding='utf-8') as f:
    json.dump(adj, f, indent=4)

print("Saved adjacency list to:", OUTPUT_PATH)
