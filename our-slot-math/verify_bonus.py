import json

# Load sample books
with open('output/sample_books.json', 'r') as f:
    books = json.load(f)

print(f"Total books: {len(books)}")

# Check for bonus
bonus_count = 0
high_check_pass = 0
high_check_fail = 0

for book in books:
    bonus_reveals = [e for e in book['events'] if e['type'] == 'bonusReveal']
    if bonus_reveals:
        bonus_count += 1
        for spin in bonus_reveals:
            board = spin['board']
            # Locked reels are indices 1, 2, 3 (reels 2, 3, 4)
            reel1 = [s['name'] for s in board[1]]
            reel2 = [s['name'] for s in board[2]]
            reel3 = [s['name'] for s in board[3]]
            
            # Check if all are HIGH symbols
            high_symbols = {'H1', 'H2', 'H3', 'H4', 'H5'}
            all_high = all(s in high_symbols for s in reel1 + reel2 + reel3)
            if all_high:
                high_check_pass += 1
            else:
                high_check_fail += 1
                print(f"❌ Book {book['id']} Spin {spin['spinNum']}: Reel2={reel1} Reel3={reel2} Reel4={reel3}")

print(f"\n✅ Books with bonus: {bonus_count}")
print(f"✅ HIGH symbols verified: {high_check_pass}")
print(f"❌ HIGH symbols FAILED: {high_check_fail}")

