import pandas as pd
import os

# Path to raw dataset
DATA_PATH = os.path.join('..', 'data', 'worldcities.csv')

# Output cleaned file
OUTPUT_PATH = os.path.join('..', 'data', 'pak_cities.csv')

# 1. Load dataset
df = pd.read_csv(DATA_PATH)

# 2. Print columns to confirm structure
print("Available Columns:", df.columns)

# 3. Filter only Pakistan
pak = df[df['country'] == 'Pakistan'][['city', 'lat', 'lng']].copy()

# 4. Rename columns for consistency
pak.columns = ['city', 'latitude', 'longitude']

# 5. Save cleaned dataset
pak.to_csv(OUTPUT_PATH, index=False)

print("Saved cleaned file:", OUTPUT_PATH)
print("Total Pakistani Cities Found:", len(pak))
