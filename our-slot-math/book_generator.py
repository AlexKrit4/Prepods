"""
Book Generator - Generate game books for RGS
"""

import csv
import json
import random
from typing import List, Dict
from pathlib import Path
from game_config import config
from game_calculations import get_board_from_reels, calculate_all_line_wins, calculate_all_line_wins_with_paytable, count_scatters, check_bonus_trigger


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


def generate_book(reel_strips: List[List[str]], book_id: int, game_type: str = 'base') -> Dict:
    """
    Generate a single game book (one spin result + optional bonus spins)
    
    Args:
        reel_strips: Reel symbol strips
        book_id: Book ID
        game_type: 'base', 'bonus', or 'bought_bonus'
    """
    
    # Random positions for each reel
    positions = [
        random.randint(0, len(reel_strips[i]) - 1)
        for i in range(config.num_reels)
    ]
    
    # Generate board
    board = get_board_from_reels(reel_strips, positions)
    
    # Convert board to frontend format: [[{name: symbol}]]
    board_formatted = []
    for reel_idx in range(config.num_reels):
        column = []
        for row_idx in range(config.num_rows[reel_idx]):
            column.append({"name": board[reel_idx][row_idx]})
        board_formatted.append(column)
    
    # Calculate wins (243 ways system)
    wins = calculate_all_line_wins(board)
    total_payout = sum(w["payout"] for w in wins)
    
    # Check for bonus trigger (3+ scatters)
    bonus_triggered = check_bonus_trigger(board)
    scatter_count, scatter_pos = count_scatters(board)
    
    # payoutMultiplier is the total win relative to total bet
    payout_multiplier = total_payout
    bonus_payout = 0  # Payouts from bonus spins
    
    # For Stake format: payoutMultiplier × 100 = cents
    TOTAL_BET_CENTS = 100
    total_payout_cents = int(round(payout_multiplier * TOTAL_BET_CENTS))
    
    # Generate bonus spins if bonus triggered
    bonus_wins = []
    if bonus_triggered:
        # Choose paytable based on game type
        bonus_paytable = config.bought_bonus_paytable if game_type == 'bought_bonus' else config.bonus_paytable
        
        # Generate 7 free spins with locked reels (HIGH symbols only)
        for spin_idx in range(config.free_spins_count):
            # Generate random positions for bonus spin
            bonus_positions = [
                random.randint(0, len(reel_strips[i]) - 1)
                for i in range(config.num_reels)
            ]
            
            bonus_board = get_board_from_reels(reel_strips, bonus_positions)
            
            # Lock reels - keep only HIGH symbols on locked positions
            for locked_reel in config.bonus_locked_reels:
                for row_idx in range(config.num_rows[locked_reel]):
                    symbol = bonus_board[locked_reel][row_idx]
                    # If not a high symbol, replace with random high symbol (NO scatters on locked reels)
                    if symbol not in config.bonus_high_symbols:
                        bonus_board[locked_reel][row_idx] = random.choice(config.bonus_high_symbols)
            
            # Calculate wins on bonus spin (using appropriate BONUS paytable)
            bonus_spin_wins = calculate_all_line_wins_with_paytable(bonus_board, bonus_paytable)
            bonus_spin_payout = sum(w["payout"] for w in bonus_spin_wins)
            bonus_payout += bonus_spin_payout
            
            # Store for later inclusion in book
            bonus_wins.append({
                "spin": spin_idx + 1,
                "board": bonus_board,
                "wins": bonus_spin_wins,
                "payout": bonus_spin_payout,
                "positions": bonus_positions
            })
    
    # Add bonus payout to total
    total_bonus_payout_cents = int(round(bonus_payout * TOTAL_BET_CENTS))
    total_with_bonus_cents = total_payout_cents + total_bonus_payout_cents
    
    # Create book events
    events = [
        {
            "index": 0,
            "type": "reveal",
            "board": board_formatted,
            "positions": positions,
            "gameType": "basegame",
            "bonusTriggered": bonus_triggered,
            "scatterCount": scatter_count,
            "scatterPositions": scatter_pos,
        },
        {
            "index": 1,
            "type": "setTotalWin",
            "amount": total_payout_cents,
        },
    ]
    
    # Add bonus event if triggered
    if bonus_triggered:
        events.insert(2, {
            "index": 2,
            "type": "bonusTriggered",
            "freeSpins": config.free_spins_count,
            "lockedReels": config.bonus_locked_reels,
        })
    
    # Add ways win events if there are wins
    if wins:
        insert_offset = 3 if bonus_triggered else 2
        for i, win in enumerate(wins):
            win_payout_cents = int(round(win["payout"] * TOTAL_BET_CENTS))
            events.insert(insert_offset + i, {
                "index": insert_offset + i,
                "type": "waysWin",
                "ways": win["ways"],
                "symbol": win["symbol"],
                "count": win["count"],
                "payout": win_payout_cents,
                "positions": win["positions"],
            })
    
    # Add bonus spins to events
    if bonus_wins:
        bonus_start_idx = len(events)
        for bonus_spin in bonus_wins:
            # Add reveal event for bonus spin
            bonus_board_formatted = []
            for reel_idx in range(config.num_reels):
                column = []
                for row_idx in range(config.num_rows[reel_idx]):
                    column.append({"name": bonus_spin["board"][reel_idx][row_idx]})
                bonus_board_formatted.append(column)
            
            events.append({
                "index": len(events),
                "type": "bonusReveal",
                "spinNum": bonus_spin["spin"],
                "board": bonus_board_formatted,
                "positions": bonus_spin["positions"],
            })
            
            # Add wins for this bonus spin
            for win in bonus_spin["wins"]:
                win_payout_cents = int(round(win["payout"] * TOTAL_BET_CENTS))
                events.append({
                    "index": len(events),
                    "type": "bonusWaysWin",
                    "spinNum": bonus_spin["spin"],
                    "ways": win["ways"],
                    "symbol": win["symbol"],
                    "count": win["count"],
                    "payout": win_payout_cents,
                    "positions": win["positions"],
                })
            
            # Add total for this bonus spin
            bonus_spin_payout_cents = int(round(bonus_spin["payout"] * TOTAL_BET_CENTS))
            events.append({
                "index": len(events),
                "type": "bonusSpinTotal",
                "spinNum": bonus_spin["spin"],
                "amount": bonus_spin_payout_cents,
            })
    
    # Add final bonus total if there were bonus spins
    if bonus_wins:
        events.append({
            "index": len(events),
            "type": "bonusTotal",
            "amount": total_bonus_payout_cents,
        })
    
    # Add final win event (includes base + bonus)
    events.append({
        "index": len(events),
        "type": "finalWin",
        "amount": total_with_bonus_cents,
    })
    
    # Reindex all events
    for i, event in enumerate(events):
        event["index"] = i
    
    book = {
        "id": book_id,
        "payoutMultiplier": payout_multiplier,  # Only base game for this single spin
        "events": events,
        "baseGameWins": payout_multiplier,
        "bonusGameWins": bonus_payout,  # For reference, but NOT added to payoutMultiplier
        "bonusTriggered": bonus_triggered,
        "freeSpinsAwarded": config.free_spins_count if bonus_triggered else 0,
        "bonusSpinPayouts": bonus_payout,  # Store separately for analysis
    }
    
    return book


def generate_books(num_books: int = 10000, game_type: str = 'base') -> List[Dict]:
    """Generate multiple books
    
    Args:
        num_books: Number of books to generate
        game_type: 'base', 'bonus', or 'bought_bonus'
    """
    print(f"Loading reels from {config.base_reels_file}...")
    reel_strips = load_reel_strips(config.base_reels_file)
    
    print(f"Generating {num_books:,} books (game_type={game_type})...")
    books = []
    
    for i in range(num_books):
        if i > 0 and i % 1000 == 0:
            print(f"  Progress: {i:,} books generated")
        
        book = generate_book(reel_strips, book_id=i + 1, game_type=game_type)
        books.append(book)
    
    return books


def save_books(books: List[Dict], filename: str = "books.json"):
    """Save books to JSON file"""
    output_path = config.output_dir / filename
    
    with open(output_path, 'w') as f:
        json.dump(books, f, indent=2)
    
    print(f"Saved {len(books):,} books to {output_path}")


def analyze_books(books: List[Dict]) -> Dict:
    """Analyze generated books"""
    # Count base game wins
    total_base_payout = sum(b["baseGameWins"] for b in books)
    total_bonus_payout = sum(b["bonusSpinPayouts"] for b in books)
    winning_books = [b for b in books if b["baseGameWins"] > 0]
    
    # For RTP: each book represents ONE SPIN (with cost = 1 unit)
    # Bonus payouts are free (cost = 0 per bonus spin, but averaged across all spins)
    # RTP calculation: (base_payouts + bonus_payouts) / num_books
    # Because: average cost per spin = 1 (the base game)
    #          bonus appears 1/P(bonus_freq) times, giving 7 free spins worth of wins
    
    total_combined_payout = total_base_payout + total_bonus_payout
    
    analysis = {
        "total_books": len(books),
        "winning_books": len(winning_books),
        "losing_books": len(books) - len(winning_books),
        "hit_rate": len(winning_books) / len(books) * 100,
        "average_payout": total_combined_payout / len(books),
        "max_payout": max(b["payoutMultiplier"] for b in books),
        "estimated_rtp": (total_combined_payout / len(books)) * 100,  # Combined RTP
        "base_rtp": (total_base_payout / len(books)) * 100,  # Base game only
        "bonus_contribution": (total_bonus_payout / len(books)) * 100,  # Bonus RTP contribution
    }
    
    return analysis


if __name__ == "__main__":
    # Generate books
    books = generate_books(num_books=10000)
    
    # Analyze
    analysis = analyze_books(books)
    
    print("\n" + "=" * 50)
    print("BOOK GENERATION RESULTS")
    print("=" * 50)
    print(f"Total Books:     {analysis['total_books']:,}")
    print(f"Winning Books:   {analysis['winning_books']:,}")
    print(f"Losing Books:    {analysis['losing_books']:,}")
    print(f"Hit Rate:        {analysis['hit_rate']:.2f}%")
    print(f"Average Payout:  {analysis['average_payout']:.4f}x")
    print(f"Max Payout:      {analysis['max_payout']:.2f}x")
    print(f"Estimated RTP:   {analysis['estimated_rtp']:.2f}%")
    print("=" * 50)
    
    # Save books
    save_books(books)
    
    # Also save a sample for testing
    sample_books = books[:100]
    save_books(sample_books, "sample_books.json")
    print(f"\nSaved 100 sample books to sample_books.json")
