import csv
import random
from game_config import config

# Key insight: Each reel can show ONE symbol at a time on the board (3 rows visible)
# So for a 5x3 board: max 5 symbols can appear (one per reel)
# For 3+ scatters on board, we need at least 3 of those 5 reels to show scatter

# If p = probability of scatter on any given reel:
# P(at least 3 show scatter) = P(Binomial(5, p) >= 3)

# To get P(X >= 3) = 1/198:
# For 5 independent events with prob p:
# P(X >= 3) ≈ C(5,3)*p^3 + C(5,4)*p^4 + C(5,5)*p^5
#           = 10*p^3 + 5*p^4 + p^5
# For small p: ≈ 10*p^3

# So: 10*p^3 ≈ 1/198
# p^3 ≈ 1/1980
# p ≈ 1/12.6 ≈ 0.079

# So we need about 1 scatter per 12-13 positions per reel
# For 42 symbols per reel: 42/13 ≈ 3.2 scatters per reel

symbols = ['H1', 'H2', 'H3', 'H4', 'H5', 'L1', 'L2', 'L3', 'L4', 'L5']
target_symbols_per_reel = 42
target_scatters_per_reel = 3  # 1/14 probability per reel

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
print(f"Created {len(reels)} reels")
total_sc = 0
for i, reel in enumerate(reels):
    sc_count = sum(1 for s in reel if s == 'SC')
    total_sc += sc_count
    print(f"  Reel {i}: {len(reel)} symbols, {sc_count} scatters ({len(reel)//sc_count:.0f}:1)")

print(f"\nTotal scatters: {total_sc}")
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
