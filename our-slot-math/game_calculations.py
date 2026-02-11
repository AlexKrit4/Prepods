"""
Game Calculations - 243 Ways-to-Win Logic
"""

from typing import List, Dict, Tuple, Optional
from game_config import config
from itertools import product


def get_board_from_reels(reel_strips: List[List[str]], positions: List[int]) -> List[List[str]]:
    """
    Generate a board from reel strips at given positions.
    Returns board as [reel][row] format.
    """
    board = []
    for reel_idx, pos in enumerate(positions):
        reel = reel_strips[reel_idx]
        reel_len = len(reel)
        column = []
        for row in range(config.num_rows[reel_idx]):
            symbol_pos = (pos + row) % reel_len
            column.append(reel[symbol_pos])
        board.append(column)
    return board


def get_symbol_positions_on_reel(board: List[List[str]], reel: int, symbol: str) -> List[int]:
    """Get all row positions where a symbol appears on a reel"""
    positions = []
    for row in range(len(board[reel])):
        if board[reel][row] == symbol:
            positions.append(row)
    return positions


def calculate_ways_wins(board: List[List[str]], paytable: Optional[Dict] = None) -> List[Dict]:
    """
    Calculate wins using 243 ways-to-win system.
    A win occurs when the same symbol appears on consecutive reels from left to right.
    The number of ways is the product of symbol counts on each winning reel.
    
    Args:
        board: The game board
        paytable: Optional custom paytable (defaults to config.paytable)
    """
    if paytable is None:
        paytable = config.paytable
    
    wins = []
    checked_symbols = set()
    
    # Check each symbol starting from reel 0
    for start_row in range(len(board[0])):
        symbol = board[0][start_row]
        
        if symbol in checked_symbols:
            continue
        checked_symbols.add(symbol)
        
        # Count positions on each consecutive reel
        positions_per_reel = []
        positions_per_reel.append(get_symbol_positions_on_reel(board, 0, symbol))
        
        # Check how far the symbol extends (must be on consecutive reels from left)
        count = 1
        for reel in range(1, len(board)):
            reel_positions = get_symbol_positions_on_reel(board, reel, symbol)
            if reel_positions:
                count += 1
                positions_per_reel.append(reel_positions)
            else:
                break
        
        # Need at least 3 matching reels for a win
        if count >= 3:
            # Calculate number of ways (product of positions on each reel)
            num_ways = 1
            for reel_pos in positions_per_reel[:count]:
                num_ways *= len(reel_pos)
            
            # Check paytable for win (single way payout, then multiply by ways)
            if (count, symbol) in paytable:
                single_payout = paytable[(count, symbol)]
                total_payout = single_payout * num_ways
                
                # Generate positions array (use first position on each reel for display)
                display_positions = [pos[0] for pos in positions_per_reel[:count]]
                # Pad with 0s for non-winning reels
                while len(display_positions) < len(board):
                    display_positions.append(0)
                
                wins.append({
                    "symbol": symbol,
                    "count": count,
                    "ways": num_ways,
                    "payout": total_payout,  # Total payout for all ways
                    "positions": display_positions,
                })
    
    return wins


def calculate_all_line_wins(board: List[List[str]]) -> List[Dict]:
    """
    Wrapper for ways-to-win calculation.
    Returns list of winning combinations with details.
    """
    return calculate_ways_wins(board)


def calculate_all_line_wins_with_paytable(board: List[List[str]], paytable: Dict) -> List[Dict]:
    """
    Calculate ways-to-win using a custom paytable.
    Used for bonus spins with reduced payouts.
    """
    return calculate_ways_wins(board, paytable)


def count_scatters(board: List[List[str]]) -> Tuple[int, List[Tuple[int, int]]]:
    """
    Count scatter symbols on the board.
    Returns (count, [(reel, row), ...])
    """
    scatter_positions = []
    for reel_idx, reel in enumerate(board):
        for row_idx, symbol in enumerate(reel):
            if symbol == config.scatter_symbol:
                scatter_positions.append((reel_idx, row_idx))
    
    return (len(scatter_positions), scatter_positions)


def check_bonus_trigger(board: List[List[str]]) -> bool:
    """Check if bonus (free spins) is triggered (3+ scatters)"""
    scatter_count, _ = count_scatters(board)
    return scatter_count >= config.bonus_scatter_count


def calculate_total_win(board: List[List[str]], bet_per_line: float) -> Tuple[float, List[Dict]]:
    """
    Calculate total win for a board.
    Returns (total_win_amount, list_of_wins)
    """
    wins = calculate_all_line_wins(board)
    total_payout = sum(w["payout"] for w in wins)
    total_win = total_payout * bet_per_line
    
    return (total_win, wins)


def simulate_spin(reel_strips: List[List[str]], bet: float) -> Dict:
    """
    Simulate a single spin.
    Returns complete spin result.
    """
    import random
    
    # Generate random positions for each reel
    positions = [
        random.randint(0, len(reel_strips[i]) - 1)
        for i in range(config.num_reels)
    ]
    
    # Generate board
    board = get_board_from_reels(reel_strips, positions)
    
    # Calculate wins (243 ways, so bet is total bet)
    wins = calculate_ways_wins(board)
    total_payout = sum(w["payout"] for w in wins)
    
    # Payout is relative to total bet (1 unit = 1x total bet)
    payout_multiplier = total_payout / 243.0  # Normalize to total bet
    
    return {
        "board": board,
        "positions": positions,
        "wins": wins,
        "total_win": payout_multiplier * bet,
        "bet": bet,
        "payout_multiplier": payout_multiplier,
    }


if __name__ == "__main__":
    # Test with sample board
    test_board = [
        ["H1", "L1", "L2"],  # Reel 0
        ["H1", "L2", "H1"],  # Reel 1 - H1 appears 2 times
        ["H1", "L3", "L4"],  # Reel 2
        ["L1", "L4", "L5"],  # Reel 3
        ["L2", "L5", "H1"],  # Reel 4
    ]
    
    print("Test Board:")
    for row in range(3):
        print([test_board[reel][row] for reel in range(5)])
    
    print("\nWays Wins:")
    wins = calculate_ways_wins(test_board)
    for win in wins:
        print(f"  {win['count']}x {win['symbol']} ({win['ways']} ways) = {win['payout']}x")
    
    total = sum(w["payout"] for w in wins)
    print(f"\nTotal Payout: {total}x (before bet normalization)")
