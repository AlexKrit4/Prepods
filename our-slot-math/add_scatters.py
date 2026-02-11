"""
Add scatter symbols to reel strips
3-scatter probability should be ~1/198 (i.e., scatter probability ~1/5.8 per position)
With 42 positions × 5 reels = 210 total symbols
Need probability ≈ 1/210 = 0.0048 per position
"""

import csv
import random
from pathlib import Path
from game_config import config

def add_scatters_to_reels(input_file: str, output_file: str, scatter_ratio: float = 1/210):
    """Add scatter symbols to reel strips"""
    
    reels_data = []
    
    # Read existing reels
    with open(input_file, 'r') as f:
        reader = csv.reader(f)
        for row in reader:
            reels_data.append(list(row))
    
    print(f"Loaded {len(reels_data)} reel positions ({len(reels_data[0])} reels)")
    print(f"Total symbols: {len(reels_data) * len(reels_data[0])}")
    
    # Add scatters randomly
    scatter_added = 0
    for row in reels_data:
        for reel_idx in range(len(row)):
            if random.random() < scatter_ratio:
                row[reel_idx] = config.scatter_symbol
                scatter_added += 1
    
    # Write updated reels
    with open(output_file, 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerows(reels_data)
    
    total_symbols = len(reels_data) * len(reels_data[0])
    actual_scatter_prob = scatter_added / total_symbols
    three_scatter_prob = actual_scatter_prob ** 3
    
    print(f"\nAdded {scatter_added} scatter symbols")
    print(f"Scatter probability: {actual_scatter_prob:.6f} (~1/{int(1/actual_scatter_prob) if actual_scatter_prob > 0 else 'inf'})")
    print(f"3-scatter probability: {three_scatter_prob:.6f} (~1/{int(1/three_scatter_prob) if three_scatter_prob > 0 else 'inf'})")
    print(f"Saved to {output_file}")

if __name__ == "__main__":
    input_path = config.reels_dir / config.base_reels_file
    output_path = config.reels_dir / config.base_reels_file
    
    # Run multiple times to get enough scatters
    random.seed()  # Use random seed
    for attempt in range(1, 11):
        add_scatters_to_reels(str(input_path), str(output_path), scatter_ratio=1/210)
        
        # Check how many scatters we have
        with open(output_path, 'r') as f:
            reader = csv.reader(f)
            scatter_count = sum(row.count('SC') for row in reader)
        
        print(f"Attempt {attempt}: Total scatters in reel = {scatter_count}")
        if scatter_count >= 4:  # At least 4 scatters in 210 symbols
            print(f"✅ Sufficient scatters added!\n")
            break
