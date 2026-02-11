import csv
import random
from pathlib import Path
from game_config import config

# First, let me check what the original structure was
# Looking back at add_scatters.py output: it had 210 total symbols (42 per reel)
# But now we only have 125 (25 per reel)

# Let me recreate from scratch with proper distribution
# We need 42 symbols per reel, with 7 scatters = 1/6 probability per reel

symbols = ['H1', 'H2', 'H3', 'H4', 'H5', 'L1', 'L2', 'L3', 'L4', 'L5']
target_symbols_per_reel = 42
target_scatters_per_reel = 7

# Create reels with proper distribution
reels = []
for reel_idx in range(config.num_reels):
    reel = []
    
    # Add regular symbols (35 total = 42 - 7 scatters)
    num_regular = target_symbols_per_reel - target_scatters_per_reel
    for i in range(num_regular):
        reel.append(symbols[i % len(symbols)])
    
    # Add scatters (7 total)
    for i in range(target_scatters_per_reel):
        reel.append('SC')
    
    # Shuffle
    random.shuffle(reel)
    reels.append(reel)

# Verify
print(f"Created {len(reels)} reels")
for i, reel in enumerate(reels):
    sc_count = sum(1 for s in reel if s == 'SC')
    print(f"  Reel {i}: {len(reel)} symbols, {sc_count} scatters")

# Transpose to CSV format (symbols × reels)
output_rows = []
for row_idx in range(target_symbols_per_reel):
    row = [reels[col_idx][row_idx] for col_idx in range(len(reels))]
    output_rows.append(row)

# Save
output_file = config.reels_dir / config.base_reels_file
with open(output_file, 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerows(output_rows)

print(f"\n✅ Regenerated {config.base_reels_file}")
print(f"Target: 1/{target_symbols_per_reel//target_scatters_per_reel:.0f} per reel")
print(f"For 3 scatters: 1/{((target_symbols_per_reel//target_scatters_per_reel)**3):.0f}")
