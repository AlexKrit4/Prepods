import json

with open('output/books.json', 'r') as f:
    books = json.load(f)

# Find first bonus book
for book in books:
    if any(e['type'] == 'bonusTriggered' for e in book['events']):
        print(f"Book ID: {book['id']}")
        
        # Find bonus reveals
        bonus_reveals = [e for e in book['events'] if e['type'] == 'bonusReveal']
        print(f"Bonus spins: {len(bonus_reveals)}\n")
        
        for i, spin in enumerate(bonus_reveals[:2]):
            board = spin['board']
            print(f"Spin {spin['spinNum']}:")
            
            # Show all reels
            for reel_idx in range(5):
                symbols = [s['name'] for s in board[reel_idx]]
                is_locked = reel_idx in [1, 2, 3]
                label = "🔒" if is_locked else "  "
                print(f"  {label} Reel {reel_idx}: {symbols}")
            
            # Check locked reels
            locked_symbols = []
            for locked_idx in [1, 2, 3]:
                locked_symbols.extend([s['name'] for s in board[locked_idx]])
            
            high_symbols = {'H1', 'H2', 'H3', 'H4', 'H5'}
            all_high = all(s in high_symbols for s in locked_symbols)
            print(f"  Locked symbols: {locked_symbols}")
            print(f"  ✅ All HIGH: {all_high}\n")
        
        break
