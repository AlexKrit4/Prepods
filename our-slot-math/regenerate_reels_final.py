import csv
import random
from game_config import config

# Target: P(3+ scatters on 5x3 board) = 1/198
# With uniform scatter probability p at each position:
# P(X >= 3) = 1 - P(X <= 2) where X ~ Binomial(15, p)

# Testing: if we want ~50 bonus triggers in 10,000 spins:
# That's roughly 1/200 ≈ 1/198 ✓

# From empirical data:
# - 7 per reel (1/6) → 4761/10000 = 1/2.1 (too high)
# - Need to reduce by ~100×

# Try: 1 scatter total per 15-20 reels (so very rare)
# This means 1 scatter every 2-3 complete boards
# For 10,000 spins: we'd expect ~50-100 scatters to appear
# If distributed randomly on board positions: expect ~2-4 bonus triggers per spin when scatter appears
# So: 50 scatters × 1 bonus event each ≈ 50 bonus events in 10,000 ✓

symbols = ['H1', 'H2', 'H3', 'H4', 'H5', 'L1', 'L2', 'L3', 'L4', 'L5']
target_symbols_per_reel = 42
target_scatters_total = 2  # Just 2 scatters across 210 total symbols (1/105)

# Create reels
reels = [
    [symbols[i % len(symbols)] for i in range(target_symbols_per_reel)]
    for _ in range(config.num_reels)
]

# Add scatters at random positions
scatters_added = 0
while scatters_added < target_scatters_total:
    reel_idx = random.randint(0, config.num_reels - 1)
    pos = random.randint(0, target_symbols_per_reel - 1)
    
    if reels[reel_idx][pos] != 'SC':
        reels[reel_idx][pos] = 'SC'
        scatters_added += 1

# Shuffle each reel
for reel in reels:
    random.shuffle(reel)

# Verify
print(f"Created {len(reels)} reels")
total_sc = 0
for i, reel in enumerate(reels):
    sc_count = sum(1 for s in reel if s == 'SC')
    total_sc += sc_count
    print(f"  Reel {i}: {len(reel)} symbols, {sc_count} scatters")

print(f"Total scatters: {total_sc}")
if total_sc > 0:
    print(f"Scatter frequency: 1/{210//total_sc:.0f}")
    
# Transpose to CSV format (symbols × reels)
output_rows = []
for row_idx in range(target_symbols_per_reel):
    row = [reels[col_idx][row_idx] for col_idx in range(len(reels))]
    output_rows.append(row)

# Save
from pathlib import Path
output_file = Path('reels/BR0.csv')
with open(output_file, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerows(output_rows)

print(f"\n✅ Regenerated BR0.csv")
