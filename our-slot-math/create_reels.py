"""
Manual Reel Creation for Low Volatility Slot
Target: RTP 96% ± 0.5%, Hit Rate 26%
"""

import csv
import random
from pathlib import Path
from game_config import config
from game_calculations import get_board_from_reels, calculate_total_win


def simulate_reels(reel_strips, num_spins=1000000):
    """Simulate with given reels"""
    total_bet = 0.0
    total_win = 0.0
    win_count = 0
    max_win = 0.0
    bet = 1.0
    bet_per_line = bet / config.get_total_lines()
    
    win_counts = {3: 0, 4: 0, 5: 0}  # Count by match length
    
    for spin in range(num_spins):
        if spin > 0 and spin % 200000 == 0:
            current_rtp = (total_win / total_bet) * 100
            current_hit = (win_count / spin) * 100
            print(f"  {spin:,} spins: RTP={current_rtp:.2f}%, Hit={current_hit:.2f}%")
        
        positions = [random.randint(0, len(reel_strips[i]) - 1) for i in range(5)]
        board = get_board_from_reels(reel_strips, positions)
        spin_win, wins = calculate_total_win(board, bet_per_line)
        
        total_bet += bet
        total_win += spin_win
        
        if spin_win > 0:
            win_count += 1
            max_win = max(max_win, spin_win)
            
            for w in wins:
                win_counts[w['count']] = win_counts.get(w['count'], 0) + 1
    
    rtp = (total_win / total_bet) * 100
    hit_rate = (win_count / num_spins) * 100
    
    return {
        "rtp": rtp,
        "hit_rate": hit_rate,
        "max_win": max_win,
        "avg_win": total_win / win_count if win_count > 0 else 0,
        "win_counts": win_counts
    }


def create_optimized_reels():
    """
    Create reels optimized for 26% hit rate and 96% RTP.
    
    Key insight: With 20 paylines, we need ~30% chance of 3+ matching
    on any line. This requires symbols to cluster on reels.
    """
    
    # Strategy: Use 24-symbol reels with grouped symbols
    # More of each symbol = higher chance of matching
    
    # Reel distributions (total 24 per reel for manageable calculations)
    reel_1 = {
        "H1": 1, "H2": 2, "H3": 2, "H4": 2, "H5": 3,
        "L1": 3, "L2": 3, "L3": 3, "L4": 3, "L5": 2
    }
    reel_2 = {
        "H1": 2, "H2": 2, "H3": 2, "H4": 3, "H5": 3,
        "L1": 2, "L2": 3, "L3": 3, "L4": 2, "L5": 2
    }
    reel_3 = {  # Middle reel - more symbols for 3-of-a-kind
        "H1": 2, "H2": 2, "H3": 3, "H4": 3, "H5": 3,
        "L1": 3, "L2": 3, "L3": 3, "L4": 3, "L5": 3
    }
    reel_4 = {
        "H1": 2, "H2": 2, "H3": 2, "H4": 2, "H5": 3,
        "L1": 3, "L2": 3, "L3": 3, "L4": 3, "L5": 3
    }
    reel_5 = {  # Last reel - fewer highs to limit 5-of-a-kind
        "H1": 1, "H2": 1, "H3": 2, "H4": 2, "H5": 2,
        "L1": 3, "L2": 3, "L3": 4, "L4": 4, "L5": 4
    }
    
    reels = []
    for idx, weights in enumerate([reel_1, reel_2, reel_3, reel_4, reel_5]):
        strip = []
        for symbol, count in weights.items():
            strip.extend([symbol] * count)
        random.shuffle(strip)
        reels.append(strip)
        print(f"Reel {idx + 1}: {len(strip)} symbols")
    
    return reels


def save_reels(reel_strips, filename="BR0.csv"):
    """Save reels to CSV"""
    filepath = config.reels_dir / filename
    max_len = max(len(r) for r in reel_strips)
    
    with open(filepath, 'w', newline='') as f:
        writer = csv.writer(f)
        for row_idx in range(max_len):
            row = [r[row_idx] if row_idx < len(r) else "" for r in reel_strips]
            writer.writerow(row)
    
    print(f"💾 Saved to {filepath}")


def run_optimization():
    """Run iterative optimization"""
    
    best_reels = None
    best_score = float('inf')
    best_stats = None
    
    # 10 symbols for 26% hit rate
    print("🎰 Optimizing reels for Low Volatility (10 symbols)...")
    print("=" * 60)
    
    for attempt in range(300):
        # Create reels with random variations
        reels = []
        for reel_idx in range(5):
            # Base distribution - 10 symbols
            # More of each symbol = higher probability of matching
            # Increase counts to boost hit rate to 26%
            weights = {
                "H1": random.randint(3, 6),
                "H2": random.randint(4, 6),
                "H3": random.randint(4, 7),
                "H4": random.randint(5, 7),
                "H5": random.randint(5, 8),
                "L1": random.randint(6, 9),
                "L2": random.randint(6, 9),
                "L3": random.randint(7, 10),
                "L4": random.randint(7, 10),
                "L5": random.randint(7, 10),
            }
            
            # Last reel - fewer highs to limit 5-of-a-kind
            if reel_idx == 4:
                weights["H1"] = max(1, weights["H1"] - 1)
                weights["H2"] = max(1, weights["H2"] - 1)
            
            strip = []
            for sym, count in weights.items():
                strip.extend([sym] * count)
            random.shuffle(strip)
            reels.append(strip)
        
        # Quick test
        stats = simulate_reels(reels, num_spins=30000)
        
        rtp_diff = abs(stats["rtp"] - 96.0)
        hit_diff = abs(stats["hit_rate"] - 26.0)
        score = rtp_diff + hit_diff
        
        if score < best_score:
            best_score = score
            best_reels = reels
            best_stats = stats
            print(f"[{attempt + 1:3d}] RTP={stats['rtp']:.1f}%, Hit={stats['hit_rate']:.1f}%, Score={score:.1f}")
            
            if rtp_diff < 1.5 and hit_diff < 2.0:
                print("  ✅ Close enough! Running verification...")
                break
    
    return best_reels, best_stats


if __name__ == "__main__":
    print("=" * 60)
    print("LOW VOLATILITY REEL OPTIMIZER")
    print("Target: RTP 96%, Hit Rate 26%")
    print("=" * 60)
    
    # Run optimization
    reels, stats = run_optimization()
    
    if reels:
        # Verify with more spins
        print("\n🔍 Verification with 500,000 spins...")
        final_stats = simulate_reels(reels, num_spins=500000)
        
        print("\n" + "=" * 60)
        print("📊 FINAL RESULTS:")
        print(f"   RTP: {final_stats['rtp']:.2f}%")
        print(f"   Hit Rate: {final_stats['hit_rate']:.2f}%")
        print(f"   Max Win: {final_stats['max_win']:.2f}x")
        print(f"   Avg Win: {final_stats['avg_win']:.2f}x")
        print(f"   Win counts: {final_stats['win_counts']}")
        
        # Save if good
        if abs(final_stats['rtp'] - 96.0) < 2.0:
            save_reels(reels, "BR0.csv")
            print("\n✅ Reels saved!")
        else:
            print("\n⚠️ RTP not in range, adjusting paytable recommended")
