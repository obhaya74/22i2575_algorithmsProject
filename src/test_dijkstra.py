import json
from dijkstra import dijkstra
import os

# Load adjacency.json created in Phase 2
ADJ_PATH = os.path.join('..', 'data', 'adjacency.json')

with open(ADJ_PATH, 'r') as f:
    adj = json.load(f)

source = "Lahore"
target = "Karachi"

path, total = dijkstra(adj, source, target)

print("Shortest Path:", path)
print("Total Distance:", total)
