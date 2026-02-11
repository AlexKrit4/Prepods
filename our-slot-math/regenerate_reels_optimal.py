import csv
import random
from game_config import config

# We want P(3+ scatters on a 5x3 board) = 1/198
# Total positions = 15
# If scatter appears with probability p at each position independently:
# P(X >= 3) where X ~ Binomial(15, p)

# Empirically testing:
# p = 1/6 (7/42) → P(X >= 3) ≈ 0.476 (50% - too high)
# We need p such that P(X >= 3) ≈ 1/198 ≈ 0.005

# For small p: P(X >= 3) ≈ C(15,3)*p^3 = 455*p^3
# So: 455*p^3 ≈ 1/198
# p^3 ≈ 1/(198*455) ≈ 1/90090
# p ≈ 1/44.8 ≈ 0.022

# So we need about 1 scatter per 40-50 symbols
# Let's use 1 per 50 → 0.84 scatters per 42-symbol reel

symbols = ['H1', 'H2', 'H3', 'H4', 'H5', 'L1', 'L2', 'L3', 'L4', 'L5']
target_symbols_per_reel = 42

# Distribute 0-1 scatter per reel (total should be ~4-5 scatters across 210 positions)
reels = []

for reel_idx in range(config.num_reels):
    reel = []
    
    # Add all regular symbols first (42 each)
    for i in range(target_symbols_per_reel):
        reel.append(symbols[i % len(symbols)])
    
    # Add scatter with low probability
    if random.random() < 0.10:  # 10% chance per reel = ~0.5 scatters per reel on average
        reel[-1] = 'SC'  # Replace one symbol with scatter
    
    # Shuffle
    random.shuffle(reel)
    reels.append(reel)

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
    print(f"Expected P(3+ scatters): ~1/{((210//(total_sc or 1))**3)//455:.0f} (rough estimate)")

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

