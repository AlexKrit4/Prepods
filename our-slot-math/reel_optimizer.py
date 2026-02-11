"""
Reel Optimizer - Generate reels for target RTP and Hit Rate
Target: RTP 96% ± 0.5%, Hit Rate 26%
"""

import csv
import random
from typing import List, Dict, Tuple
from pathlib import Path
from game_config import config
from game_calculations import get_board_from_reels, calculate_total_win


def generate_reel_strip(symbol_weights: Dict[str, int]) -> List[str]:
    """Generate a reel strip based on symbol weights"""
    strip = []
    
    # Add symbols based on weights
    for symbol, count in symbol_weights.items():
        strip.extend([symbol] * count)
    
    # Shuffle to distribute symbols
    random.shuffle(strip)
    
    return strip


def simulate_with_reels(reel_strips: List[List[str]], num_spins: int = 500000) -> Dict:
    """Quick simulation with given reels"""
    total_bet = 0.0
    total_win = 0.0
    win_count = 0
    max_win = 0.0
    bet = 1.0
    bet_per_line = bet / config.get_total_lines()
    
    for _ in range(num_spins):
        positions = [random.randint(0, len(reel_strips[i]) - 1) for i in range(config.num_reels)]
        board = get_board_from_reels(reel_strips, positions)
        spin_win, _ = calculate_total_win(board, bet_per_line)
        
        total_bet += bet
        total_win += spin_win
        
        if spin_win > 0:
            win_count += 1
            max_win = max(max_win, spin_win)
    
    return {
        "rtp": (total_win / total_bet) * 100,
        "hit_rate": (win_count / num_spins) * 100,
        "max_win": max_win,
        "avg_win": total_win / win_count if win_count > 0 else 0
    }


def create_balanced_reels() -> List[List[str]]:
    """
    Create reels optimized for:
    - RTP: 96%
    - Hit Rate: 26%
    - Low volatility
    
    Strategy:
    - Use 40-symbol reels (good balance)
    - Distribute symbols to maximize 3-of-a-kind
    - Keep 5-of-a-kind very rare
    """
    
    # Weights tuned for 26% hit rate and 96% RTP
    # Larger numbers = more frequent
    reel_configs = [
        # Reel 1 - Starting reel, controls initial symbol
        {"H1": 2, "H2": 2, "H3": 3, "H4": 3, "H5": 4, "L1": 5, "L2": 5, "L3": 5, "L4": 5, "L5": 6},
        # Reel 2 - Similar distribution
        {"H1": 2, "H2": 2, "H3": 3, "H4": 3, "H5": 4, "L1": 5, "L2": 5, "L3": 5, "L4": 5, "L5": 6},
        # Reel 3 - Middle reel, slightly more hits for 3-of-a-kind
        {"H1": 3, "H2": 3, "H3": 4, "H4": 4, "H5": 5, "L1": 6, "L2": 6, "L3": 5, "L4": 5, "L5": 4},
        # Reel 4 - Start reducing for 4-of-a-kind control
        {"H1": 2, "H2": 2, "H3": 3, "H4": 3, "H5": 4, "L1": 5, "L2": 5, "L3": 6, "L4": 6, "L5": 6},
        # Reel 5 - Last reel, controls 5-of-a-kind rarity
        {"H1": 1, "H2": 2, "H3": 2, "H4": 3, "H5": 3, "L1": 4, "L2": 4, "L3": 7, "L4": 7, "L5": 7},
    ]
    
    reels = []
    for reel_idx, weights in enumerate(reel_configs):
        strip = generate_reel_strip(weights)
        reels.append(strip)
        print(f"  Reel {reel_idx + 1}: {len(strip)} symbols")
    
    return reels


def fine_tune_reels(target_rtp: float = 96.0, target_hit_rate: float = 26.0, iterations: int = 200) -> List[List[str]]:
    """Fine tune reels with random variations to hit targets"""
    
    print(f"🎯 Target: RTP {target_rtp}%, Hit Rate {target_hit_rate}%")
    print("=" * 60)
    
    best_reels = None
    best_score = float('inf')
    best_stats = None
    
    for iteration in range(iterations):
        reels = []
        for reel_idx in range(5):
            # Weights adjusted for ~26% hit rate and 96% RTP
            # More low symbols = more frequent 3-of-a-kind
            weights = {
                "H1": random.randint(2, 4),
                "H2": random.randint(2, 5),
                "H3": random.randint(3, 5),
                "H4": random.randint(3, 6),
                "H5": random.randint(4, 6),
                "L1": random.randint(5, 8),
                "L2": random.randint(5, 8),
                "L3": random.randint(6, 9),
                "L4": random.randint(6, 9),
                "L5": random.randint(6, 9),
            }
            
            # Last reel: reduce symbols to control 5-of-a-kind
            if reel_idx == 4:
                for sym in weights:
                    weights[sym] = max(1, weights[sym] - random.randint(0, 2))
            
            strip = generate_reel_strip(weights)
            reels.append(strip)
        
        # Quick simulation with fewer spins for speed
        stats = simulate_with_reels(reels, num_spins=50000)
        
        # Score
        rtp_diff = abs(stats["rtp"] - target_rtp)
        hit_diff = abs(stats["hit_rate"] - target_hit_rate)
        
        # Strong penalty if outside acceptable range
        if stats["rtp"] < 95 or stats["rtp"] > 97:
            rtp_diff *= 2
        if stats["hit_rate"] < 24 or stats["hit_rate"] > 28:
            hit_diff *= 2
        
        score = rtp_diff + hit_diff
        
        if score < best_score:
            best_score = score
            best_reels = reels
            best_stats = stats
            print(f"  [{iteration + 1:3d}] RTP={stats['rtp']:.2f}%, Hit={stats['hit_rate']:.2f}%, Score={score:.2f}")
            
            # Early exit if we hit targets
            if rtp_diff < 0.5 and hit_diff < 1.0:
                print("  🎯 Target reached!")
                break
    
    print("\n" + "=" * 60)
    print(f"✅ BEST RESULT:")
    print(f"   RTP: {best_stats['rtp']:.2f}%")
    print(f"   Hit Rate: {best_stats['hit_rate']:.2f}%")
    print(f"   Max Win: {best_stats['max_win']:.2f}x")
    print(f"   Avg Win: {best_stats['avg_win']:.2f}x")
    
    return best_reels


def save_reels(reel_strips: List[List[str]], filename: str = "BR0.csv"):
    """Save reel strips to CSV"""
    filepath = config.reels_dir / filename
    
    # Find max length
    max_len = max(len(r) for r in reel_strips)
    
    with open(filepath, 'w', newline='') as f:
        writer = csv.writer(f)
        for row_idx in range(max_len):
            row = []
            for reel in reel_strips:
                if row_idx < len(reel):
                    row.append(reel[row_idx])
                else:
                    row.append("")
            writer.writerow(row)
    
    print(f"💾 Saved reels to {filepath}")


def verify_reels(filename: str = "BR0.csv", num_spins: int = 1000000):
    """Final verification with more spins"""
    print(f"\n🔍 Final verification with {num_spins:,} spins...")
    
    filepath = config.reels_dir / filename
    reel_strips = [[] for _ in range(5)]
    
    with open(filepath, 'r') as f:
        reader = csv.reader(f)
        for row in reader:
            for reel_idx, symbol in enumerate(row):
                if reel_idx < 5 and symbol.strip():
                    reel_strips[reel_idx].append(symbol.strip())
    
    print(f"   Reel lengths: {[len(r) for r in reel_strips]}")
    
    stats = simulate_with_reels(reel_strips, num_spins)
    
    print(f"\n📊 FINAL STATS ({num_spins:,} spins):")
    print(f"   RTP: {stats['rtp']:.3f}%")
    print(f"   Hit Rate: {stats['hit_rate']:.2f}%")
    print(f"   Max Win: {stats['max_win']:.2f}x")
    print(f"   Avg Win per hit: {stats['avg_win']:.3f}x")
    
    return stats


if __name__ == "__main__":
    print("🎰 REEL OPTIMIZER - Low Volatility Slot")
    print("=" * 60)
    
    # Fine tune reels
    print("\n🔄 Fine-tuning reels...")
    optimal_reels = fine_tune_reels(target_rtp=96.0, target_hit_rate=26.0, iterations=300)
    
    # Save
    save_reels(optimal_reels, "BR0.csv")
    
    # Verify
    verify_reels("BR0.csv", num_spins=1000000)
