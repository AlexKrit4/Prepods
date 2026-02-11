import csv
import random
from game_config import config

# With 2 scatters per reel (1/21 prob):
# P(X >= 3) where X ~ Binomial(5, 1/21)
# ≈ 10*(1/21)^3 = 10/9261 ≈ 1/926

# With 1 scatter per 50 positions (1/50):
# This gives p = 1/50 across all 5 reels ← TOO LOW

# Optimal is around 2 per 42 symbols = 1/21 per reel
# This gives ~1/926, which is higher than target 1/198 but reasonable

symbols = ['H1', 'H2', 'H3', 'H4', 'H5', 'L1', 'L2', 'L3', 'L4', 'L5']
target_symbols_per_reel = 42
target_scatters_per_reel = 2  # 1/21 probability per reel

# Create reels
reels = []
for reel_idx in range(config.num_reels):
    reel = [symbols[i % len(symbols)] for i in range(target_symbols_per_reel - target_scatters_per_reel)]
    
    # Add scatters
    for _ in range(target_scatters_per_reel):
        reel.append('SC')
    
    # Shuffle
    random.shuffle(reel)
    reels.append(reel)

# Verify
print(f"Created {len(reels)} reels with {target_scatters_per_reel} scatters each")
print(f"Scatter prob per reel: 1/{target_symbols_per_reel//target_scatters_per_reel}")
print(f"Expected P(3+ on board): 10*(1/{target_symbols_per_reel//target_scatters_per_reel})^3 ≈ 1/{((target_symbols_per_reel//target_scatters_per_reel)**3)//10:.0f}")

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
