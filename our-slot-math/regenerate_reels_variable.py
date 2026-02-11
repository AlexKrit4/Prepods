import csv
import random
from game_config import config

# Current: 2 per reel → 1/40 probability
# Target: ~1/200 probability
# Ratio: 200/40 = 5, so we need to reduce scatter count by ~5×

# Try: 1 scatter total per 2 reels = 2.5 scatters across 5 reels
# Or: reels have varying amounts

symbols = ['H1', 'H2', 'H3', 'H4', 'H5', 'L1', 'L2', 'L3', 'L4', 'L5']
target_symbols_per_reel = 42

# Scatter distribution: [1, 1, 1, 0, 0] or similar for ~0.6 scatters per reel average
scatter_counts = [1, 1, 1, 0, 0]  # Total 3 scatters across 5 reels

# Create reels
reels = []
for reel_idx in range(config.num_reels):
    target_scatters = scatter_counts[reel_idx]
    reel = [symbols[i % len(symbols)] for i in range(target_symbols_per_reel - target_scatters)]
    
    # Add scatters
    for _ in range(target_scatters):
        reel.append('SC')
    
    # Shuffle
    random.shuffle(reel)
    reels.append(reel)

# Verify
print(f"Scatter distribution: {scatter_counts} (total: {sum(scatter_counts)})")
avg_scatter_prob = sum(scatter_counts) / config.num_reels / target_symbols_per_reel
print(f"Average scatter prob per position: {avg_scatter_prob:.4f}")

# With only 3 scatters total and some reels having 0, we can't get 3+ on same board
# unless all 3 appear in one spin

# Let me recalculate for 5 reels with varying probabilities:
# P(get 3 specific reels) = P(reel[0] scatter) * P(reel[1] scatter) * P(reel[2] scatter) * ...
# If reels have different probabilities p1, p2, p3, p4, p5:
# P(3+) = sum of all C(5,3) combinations

# Scatter distribution - reduced to target ~1/198 probability
# Current [3,3,2,2,2] gives ~1/20
# Need ~10x less frequent, so try [1,1,1,1,1] = 5 total scatters
scatter_counts = [1, 1, 1, 1, 1]  # Total 5 scatters

# Create reels
reels = []
for reel_idx in range(config.num_reels):
    target_scatters = scatter_counts[reel_idx]
    reel = [symbols[i % len(symbols)] for i in range(target_symbols_per_reel - target_scatters)]
    
    # Add scatters
    for _ in range(target_scatters):
        reel.append('SC')
    
    # Shuffle
    random.shuffle(reel)
    reels.append(reel)

# Verify
print(f"\nFinal scatter distribution: {scatter_counts}")
for i, (reel, sc_count) in enumerate(zip(reels, scatter_counts)):
    prob = 1 / (target_symbols_per_reel // (sc_count or 42))
    print(f"  Reel {i}: {sc_count} scatters (1/{target_symbols_per_reel//max(1,sc_count)})")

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
