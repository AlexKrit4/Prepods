"""
Run file - Main entry point for Math SDK
"""

from game_config import config
from rtp_simulator import simulate_rtp, print_results
from book_generator import generate_books, save_books, analyze_books


def main():
    print("=" * 60)
    print("OUR SLOT - MATH SDK")
    print("=" * 60)
    print(f"Game: {config.working_name}")
    print(f"Game ID: {config.game_id}")
    print(f"Target RTP: {config.rtp * 100}%")
    print(f"Board: {config.num_reels}x{config.num_rows[0]}")
    print(f"Paylines: {config.get_total_lines()}")
    print(f"Symbols: {len(config.all_symbols)}")
    print("=" * 60)
    
    print("\n[1/3] Running RTP Simulation...")
    rtp_results = simulate_rtp(num_spins=100000, bet=1.0)
    print_results(rtp_results)
    
    print("\n[2/3] Generating Game Books (Base + Free Spins)...")
    books = generate_books(num_books=10000)
    
    print("\n[3/3] Generating Bought Bonus Books...")
    bought_bonus_books = generate_books(num_books=2000, game_type='bought_bonus')
    
    print("\n" + "=" * 60)
    print("BOOK ANALYSIS - BASE + FREE SPINS")
    print("=" * 60)
    analysis = analyze_books(books)
    print(f"Total Books:     {analysis['total_books']:,}")
    print(f"Hit Rate:        {analysis['hit_rate']:.2f}%")
    print(f"Estimated RTP:   {analysis['estimated_rtp']:.2f}%")
    print(f"Max Payout:      {analysis['max_payout']:.2f}x")
    print("=" * 60)
    
    print("\n" + "=" * 60)
    print("BOOK ANALYSIS - BOUGHT BONUS")
    print("=" * 60)
    bought_analysis = analyze_books(bought_bonus_books)
    print(f"Total Books:     {bought_analysis['total_books']:,}")
    print(f"Hit Rate:        {bought_analysis['hit_rate']:.2f}%")
    print(f"Estimated RTP:   {bought_analysis['estimated_rtp']:.2f}%")
    print(f"Max Payout:      {bought_analysis['max_payout']:.2f}x")
    print("=" * 60)
    
    # Save books
    save_books(books, "books.json")
    save_books(bought_bonus_books, "bought_bonus_books.json")
    
    # Save samples for testing
    sample_books = books[:100]
    save_books(sample_books, "sample_books.json")
    
    print("\n✅ Math SDK generation complete!")
    print(f"   Output: {config.output_dir}")


if __name__ == "__main__":
    main()
