import csv
import random
from pathlib import Path
from game_config import config

# Load existing reels
input_file = config.reels_dir / config.base_reels_file
with open(input_file, 'r') as f:
    reader = csv.reader(f)
    rows = list(reader)

print(f"Reel format: {len(rows)} rows, {len(rows[0])} columns")
print(f"Expected reels: {config.num_reels}")

# Transpose to work with reels as lists
# Each column is a reel (only take first 5 columns)
reels = [
    [rows[row_idx][col_idx] for row_idx in range(len(rows))]
    for col_idx in range(min(config.num_reels, len(rows[0])))
]

print(f"Working with reels: {len(reels)} reels, {len(reels[0])} symbols each")

# Count current scatters
sc_count = sum(s.count('SC') for s in reels for s in [s] if isinstance(s, str))
print(f"Current scatter count: {sum(1 for reel in reels for s in reel if s == 'SC')}")

# Remove existing scatters first
reels_without_scatter = [
    [symbol for symbol in reel if symbol != 'SC']
    for reel in reels
]

print(f"After removing scatters: {len(reels_without_scatter[0])} symbols per reel")

# Add new scatters: 7 per reel gives us ~1/6 per reel = 1/216 for 3 scatters (close to target 1/198)
target_scatter_count = 7

for reel_idx, reel in enumerate(reels_without_scatter):
    # Randomly select positions to insert SC
    positions = random.sample(range(len(reel) + target_scatter_count), target_scatter_count)
    
    for pos in sorted(positions, reverse=True):
        reel.insert(pos, 'SC')

# Verify
print(f"\nNew scatter count per reel: {sum(1 for s in reels_without_scatter[0] if s == 'SC')}")
print(f"Symbols per reel: {len(reels_without_scatter[0])}")
print(f"Scatter probability per position: 1/{len(reels_without_scatter[0])//7:.0f}")
print(f"For 3 scatters: 1/{((len(reels_without_scatter[0])//7)**3):.0f}")

# Transpose back to CSV format (rows × columns)
output_rows = []
for row_idx in range(len(reels_without_scatter[0])):
    output_row = [reels_without_scatter[col_idx][row_idx] for col_idx in range(len(reels_without_scatter))]
    output_rows.append(output_row)

# Save new reels
output_file = config.reels_dir / config.base_reels_file
with open(output_file, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerows(output_rows)

print(f"\n✅ Updated {config.base_reels_file}")
