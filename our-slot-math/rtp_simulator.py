"""
RTP Simulator - Calculate Return to Player percentage
"""

import csv
import random
from typing import List, Dict
from pathlib import Path
from game_config import config
from game_calculations import get_board_from_reels, calculate_total_win


def load_reel_strips(filename: str) -> List[List[str]]:
    """Load reel strips from CSV file"""
    filepath = config.reels_dir / filename
    reels = [[] for _ in range(config.num_reels)]
    
    with open(filepath, 'r') as f:
        reader = csv.reader(f)
        for row in reader:
            for reel_idx, symbol in enumerate(row):
                if reel_idx < config.num_reels:
                    reels[reel_idx].append(symbol.strip())
    
    return reels


def simulate_rtp(num_spins: int = 1000000, bet: float = 1.0) -> Dict:
    """
    Simulate many spins to calculate RTP.
    """
    print(f"Loading reels from {config.base_reels_file}...")
    reel_strips = load_reel_strips(config.base_reels_file)
    
    print(f"Reel lengths: {[len(r) for r in reel_strips]}")
    
    total_bet = 0.0
    total_win = 0.0
    win_count = 0
    max_win = 0.0
    win_distribution = {}
    
    # For 243 ways: bet_per_way = total_bet (payout is multiplier of total bet)
    # Since paytable is already normalized to total bet
    bet_multiplier = 1.0  # Payouts are multipliers of total bet
    
    print(f"\nSimulating {num_spins:,} spins...")
    
    for spin in range(num_spins):
        if spin > 0 and spin % 100000 == 0:
            current_rtp = (total_win / total_bet) * 100 if total_bet > 0 else 0
            print(f"  Progress: {spin:,} spins, Current RTP: {current_rtp:.2f}%")
        
        # Random positions
        positions = [
            random.randint(0, len(reel_strips[i]) - 1)
            for i in range(config.num_reels)
        ]
        
        # Generate board
        board = get_board_from_reels(reel_strips, positions)
        
        # Calculate win (for 243 ways, payout is already total bet multiplier)
        spin_win, wins = calculate_total_win(board, bet_multiplier)
        
        total_bet += bet
        total_win += spin_win
        
        if spin_win > 0:
            win_count += 1
            max_win = max(max_win, spin_win)
            
            # Track win distribution
            multiplier = round(spin_win / bet, 1)
            win_distribution[multiplier] = win_distribution.get(multiplier, 0) + 1
    
    rtp = (total_win / total_bet) * 100
    hit_frequency = (win_count / num_spins) * 100
    
    results = {
        "num_spins": num_spins,
        "total_bet": total_bet,
        "total_win": total_win,
        "rtp": rtp,
        "hit_frequency": hit_frequency,
        "win_count": win_count,
        "max_win": max_win,
        "max_win_multiplier": max_win / bet,
        "average_win": total_win / win_count if win_count > 0 else 0,
    }
    
    return results


def print_results(results: Dict):
    """Print simulation results"""
    print("\n" + "=" * 60)
    print("RTP SIMULATION RESULTS")
    print("=" * 60)
    print(f"Total Spins:      {results['num_spins']:,}")
    print(f"Total Bet:        ${results['total_bet']:,.2f}")
    print(f"Total Win:        ${results['total_win']:,.2f}")
    print("-" * 60)
    print(f"RTP:              {results['rtp']:.2f}%")
    print(f"Target RTP:       {config.rtp * 100:.2f}%")
    print(f"Difference:       {results['rtp'] - config.rtp * 100:+.2f}%")
    print("-" * 60)
    print(f"Hit Frequency:    {results['hit_frequency']:.2f}%")
    print(f"Win Count:        {results['win_count']:,}")
    print(f"Max Win:          ${results['max_win']:.2f} ({results['max_win_multiplier']:.1f}x)")
    print(f"Average Win:      ${results['average_win']:.2f}")
    print("=" * 60)


if __name__ == "__main__":
    # Run simulation
    results = simulate_rtp(num_spins=100000, bet=1.0)
    print_results(results)
