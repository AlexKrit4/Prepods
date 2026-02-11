import csv
from game_config import config

# Count scatters in reel
with open(config.reels_dir / config.base_reels_file, 'r') as f:
    reader = csv.reader(f)
    rows = list(reader)

# Count SC symbols
sc_count = sum(row.count('SC') for row in rows)
total_symbols = sum(len(row) for row in rows)
total_positions = total_symbols / config.num_reels

print(f"Scatter count: {sc_count}")
print(f"Total symbols: {total_symbols}")
print(f"Symbols per reel: {total_positions}")
print(f"Scatter probability per position: 1/{total_positions/sc_count:.0f}")
print(f"\nFor 3 scatters: (1/{total_positions/sc_count:.0f})^3 = 1/{((total_positions/sc_count)**3):.0f}")
