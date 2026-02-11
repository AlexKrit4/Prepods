"""
Our Slot Game - Configuration File
Based on Stake Engine Math SDK
"""

import os
from pathlib import Path


class GameConfig:
    """Configuration for our 5x3 slot game with 10 symbols"""

    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super().__new__(cls)
        return cls._instance

    def __init__(self):
        # Game Identification
        self.game_id = "our_slot_base"
        self.provider_number = 0
        self.working_name = "Our Slot - Base Game"
        self.wincap = 500.0  # Low volatility: max 500x total bet
        self.win_type = "ways"  # 243 ways-to-win
        self.rtp = 0.9600  # 96% RTP
        
        # Game Dimensions
        self.num_reels = 5
        self.num_rows = [3] * self.num_reels  # 3 rows on each reel
        
        # 243 Ways-to-Win (3^5 = 243 ways)
        self.total_ways = 243
        
        # Paytable - (count, symbol): payout_multiplier
        # Payouts are per SINGLE WAY, then multiplied by num_ways
        # Final result already normalized to total bet (no division by 243)
        # 10 SYMBOLS - calibrated for RTP ~96% including bonus (0.67x multiplier)
        self.paytable = {
            # High paying symbols (5 symbols)
            (5, "H1"): 50.25,  # 75 * 0.67 = 50.25
            (4, "H1"): 10.05,  # 15 * 0.67 = 10.05
            (3, "H1"): 1.675,  # 2.5 * 0.67 = 1.675
            
            (5, "H2"): 33.5,   # 50 * 0.67 = 33.5
            (4, "H2"): 6.7,    # 10 * 0.67 = 6.7
            (3, "H2"): 1.34,   # 2 * 0.67 = 1.34
            
            (5, "H3"): 25.46,  # 38 * 0.67 = 25.46
            (4, "H3"): 5.025,  # 7.5 * 0.67 = 5.025
            (3, "H3"): 1.005,  # 1.5 * 0.67 = 1.005
            
            (5, "H4"): 16.75,  # 25 * 0.67 = 16.75
            (4, "H4"): 3.35,   # 5 * 0.67 = 3.35
            (3, "H4"): 0.8375, # 1.25 * 0.67 = 0.8375
            
            (5, "H5"): 13.4,   # 20 * 0.67 = 13.4
            (4, "H5"): 2.68,   # 4 * 0.67 = 2.68
            (3, "H5"): 0.67,   # 1 * 0.67 = 0.67
            
            # Low paying symbols (5 symbols) - frequent
            (5, "L1"): 8.375,  # 12.5 * 0.67 = 8.375
            (4, "L1"): 1.675,  # 2.5 * 0.67 = 1.675
            (3, "L1"): 0.335,  # 0.5 * 0.67 = 0.335
            
            (5, "L2"): 8.375,  # 12.5 * 0.67 = 8.375
            (4, "L2"): 1.675,  # 2.5 * 0.67 = 1.675
            (3, "L2"): 0.335,  # 0.5 * 0.67 = 0.335
            
            (5, "L3"): 6.7,    # 10 * 0.67 = 6.7
            (4, "L3"): 1.34,   # 2 * 0.67 = 1.34
            (3, "L3"): 0.268,  # 0.4 * 0.67 = 0.268
            
            (5, "L4"): 6.7,    # 10 * 0.67 = 6.7
            (4, "L4"): 1.34,   # 2 * 0.67 = 1.34
            (3, "L4"): 0.268,  # 0.4 * 0.67 = 0.268
            
            (5, "L5"): 6.7,    # 10 * 0.67 = 6.7
            (4, "L5"): 1.34,   # 2 * 0.67 = 1.34
            (3, "L5"): 0.268,  # 0.4 * 0.67 = 0.268
        }
        
        # BONUS PAYTABLE - lower payouts for free spins
        # Reduced by 70% compared to base game to balance 7 free spins
        self.bonus_paytable = {
            # High paying symbols (5 symbols)
            (5, "H1"): 27,    # 90 * 0.3 = 27
            (4, "H1"): 5.4,   # 18 * 0.3 = 5.4
            (3, "H1"): 0.9,   # 3 * 0.3 = 0.9
            
            (5, "H2"): 18,    # 60 * 0.3 = 18
            (4, "H2"): 3.6,   # 12 * 0.3 = 3.6
            (3, "H2"): 0.72,  # 2.4 * 0.3 = 0.72
            
            (5, "H3"): 13.5,  # 45 * 0.3 = 13.5
            (4, "H3"): 2.7,   # 9 * 0.3 = 2.7
            (3, "H3"): 0.54,  # 1.8 * 0.3 = 0.54
            
            (5, "H4"): 9,     # 30 * 0.3 = 9
            (4, "H4"): 1.8,   # 6 * 0.3 = 1.8
            (3, "H4"): 0.45,  # 1.5 * 0.3 = 0.45
            
            (5, "H5"): 7.2,   # 24 * 0.3 = 7.2
            (4, "H5"): 1.44,  # 4.8 * 0.3 = 1.44
            (3, "H5"): 0.36,  # 1.2 * 0.3 = 0.36
            
            # Low paying symbols (5 symbols) - frequent
            (5, "L1"): 4.5,   # 15 * 0.3 = 4.5
            (4, "L1"): 0.9,   # 3 * 0.3 = 0.9
            (3, "L1"): 0.18,  # 0.6 * 0.3 = 0.18
            
            (5, "L2"): 4.5,   # 15 * 0.3 = 4.5
            (4, "L2"): 0.9,   # 3 * 0.3 = 0.9
            (3, "L2"): 0.18,  # 0.6 * 0.3 = 0.18
            
            (5, "L3"): 3.6,   # 12 * 0.3 = 3.6
            (4, "L3"): 0.72,  # 2.4 * 0.3 = 0.72
            (3, "L3"): 0.144, # 0.48 * 0.3 = 0.144
            
            (5, "L4"): 3.6,   # 12 * 0.3 = 3.6
            (4, "L4"): 0.72,  # 2.4 * 0.3 = 0.72
            (3, "L4"): 0.144, # 0.48 * 0.3 = 0.144
            
            (5, "L5"): 3.6,   # 12 * 0.3 = 3.6
            (4, "L5"): 0.72,  # 2.4 * 0.3 = 0.72
            (3, "L5"): 0.144, # 0.48 * 0.3 = 0.144
        }
        
        # BOUGHT BONUS PAYTABLE - balanced for 90-96% RTP when purchased at 65x cost
        # Reduced by 60% compared to base game (0.4x multiplier)
        self.bought_bonus_paytable = {
            # High paying symbols (5 symbols)
            (5, "H1"): 20.1,   # 50.25 * 0.4 = 20.1
            (4, "H1"): 4.02,   # 10.05 * 0.4 = 4.02
            (3, "H1"): 0.67,   # 1.675 * 0.4 = 0.67
            
            (5, "H2"): 13.4,   # 33.5 * 0.4 = 13.4
            (4, "H2"): 2.68,   # 6.7 * 0.4 = 2.68
            (3, "H2"): 0.536,  # 1.34 * 0.4 = 0.536
            
            (5, "H3"): 10.184, # 25.46 * 0.4 = 10.184
            (4, "H3"): 2.01,   # 5.025 * 0.4 = 2.01
            (3, "H3"): 0.402,  # 1.005 * 0.4 = 0.402
            
            (5, "H4"): 6.7,    # 16.75 * 0.4 = 6.7
            (4, "H4"): 1.34,   # 3.35 * 0.4 = 1.34
            (3, "H4"): 0.335,  # 0.8375 * 0.4 = 0.335
            
            (5, "H5"): 5.36,   # 13.4 * 0.4 = 5.36
            (4, "H5"): 1.072,  # 2.68 * 0.4 = 1.072
            (3, "H5"): 0.268,  # 0.67 * 0.4 = 0.268
            
            # Low paying symbols (5 symbols) - frequent
            (5, "L1"): 3.35,   # 8.375 * 0.4 = 3.35
            (4, "L1"): 0.67,   # 1.675 * 0.4 = 0.67
            (3, "L1"): 0.134,  # 0.335 * 0.4 = 0.134
            
            (5, "L2"): 3.35,   # 8.375 * 0.4 = 3.35
            (4, "L2"): 0.67,   # 1.675 * 0.4 = 0.67
            (3, "L2"): 0.134,  # 0.335 * 0.4 = 0.134
            
            (5, "L3"): 2.68,   # 6.7 * 0.4 = 2.68
            (4, "L3"): 0.536,  # 1.34 * 0.4 = 0.536
            (3, "L3"): 0.1072, # 0.268 * 0.4 = 0.1072
            
            (5, "L4"): 2.68,   # 6.7 * 0.4 = 2.68
            (4, "L4"): 0.536,  # 1.34 * 0.4 = 0.536
            (3, "L4"): 0.1072, # 0.268 * 0.4 = 0.1072
            
            (5, "L5"): 2.68,   # 6.7 * 0.4 = 2.68
            (4, "L5"): 0.536,  # 1.34 * 0.4 = 0.536
            (3, "L5"): 0.1072, # 0.268 * 0.4 = 0.1072
        }
        
        # Bonus configuration
        self.bonus_scatter_count = 3  # Need 3 scatters to trigger bonus
        self.free_spins_count = 7     # 7 free spins in bonus
        self.bonus_locked_reels = [1, 2, 3]  # Reels 2, 3, 4 (0-indexed: 1, 2, 3)
        self.bonus_high_symbols = ["H1", "H2", "H3", "H4", "H5"]  # Only high symbols in locked positions
        
        # Scatter configuration
        self.scatter_symbol = "SC"
        self.scatter_payout = 0  # Scatters don't pay on lines, only trigger bonus
        
        # All symbols in the game (10 symbols + scatter)
        self.all_symbols = ["H1", "H2", "H3", "H4", "H5", "L1", "L2", "L3", "L4", "L5", "SC"]
        
        # Symbol colors (for frontend)
        self.symbol_colors = {
            "H1": "#FFD700",  # Gold
            "H2": "#FF69B4",  # Hot Pink
            "H3": "#00BFFF",  # Deep Sky Blue
            "H4": "#00FF00",  # Lime
            "H5": "#FF4500",  # Orange Red
            "L1": "#9370DB",  # Medium Purple
            "L2": "#20B2AA",  # Light Sea Green
            "L3": "#FFB6C1",  # Light Pink
            "L4": "#87CEEB",  # Sky Blue
            "L5": "#DEB887",  # Burlywood
            "SC": "#FFFF00",  # Yellow - Scatter
        }
        
        # Bet configuration
        self.min_bet = 0.1
        self.max_bet = 100
        self.default_bet = 1
        
        # Base game reels file
        self.base_reels_file = "BR0.csv"
        
        # Paths
        self.game_dir = Path(__file__).parent
        self.reels_dir = self.game_dir / "reels"
        self.output_dir = self.game_dir / "output"
        
        # Create output directory if it doesn't exist
        self.output_dir.mkdir(exist_ok=True)

    def get_paytable_for_symbol(self, symbol: str) -> dict:
        """Get all payouts for a specific symbol"""
        return {
            count: payout
            for (count, sym), payout in self.paytable.items()
            if sym == symbol
        }

    def get_total_lines(self) -> int:
        """Get total number of ways (243 for 3x5 grid)"""
        return self.total_ways

    def is_high_symbol(self, symbol: str) -> bool:
        """Check if symbol is high-paying"""
        return symbol.startswith("H")

    def is_low_symbol(self, symbol: str) -> bool:
        """Check if symbol is low-paying"""
        return symbol.startswith("L")


# Singleton instance
config = GameConfig()

if __name__ == "__main__":
    print("=" * 50)
    print("OUR SLOT - GAME CONFIGURATION")
    print("=" * 50)
    print(f"Game ID: {config.game_id}")
    print(f"RTP Target: {config.rtp * 100}%")
    print(f"Board: {config.num_reels} reels x {config.num_rows[0]} rows")
    print(f"Paylines: {config.get_total_lines()}")
    print(f"Symbols: {len(config.all_symbols)}")
    print(f"\nSymbols:")
    for symbol in config.all_symbols:
        symbol_type = "HIGH" if config.is_high_symbol(symbol) else "LOW"
        payouts = config.get_paytable_for_symbol(symbol)
        print(f"  {symbol} ({symbol_type}): {payouts}")
