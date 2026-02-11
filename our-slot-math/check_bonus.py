import json

with open('output/books.json') as f:
    books = json.load(f)

# Find books with bonus
bonus_count = 0
total_bonus_payout = 0
total_base_from_bonus_books = 0

for book in books:
    if book['bonusTriggered']:
        bonus_count += 1
        base = book['baseGameWins']
        bonus = book['bonusSpinPayouts']
        total_bonus_payout += bonus
        total_base_from_bonus_books += base
        
        if bonus_count <= 10:
            print(f'Book {book["id"]:5d} - BONUS: base={base:7.2f}x, bonus={bonus:7.2f}x (7 spins), total={base+bonus:7.2f}x')

print(f'\nTotal bonus books in 10,000 sample: {bonus_count}')
print(f'Estimated probability: 1/{10000//bonus_count if bonus_count > 0 else "inf"}')
if bonus_count > 0:
    print(f'Average base game when bonus: {total_base_from_bonus_books / bonus_count:.2f}x')
    print(f'Average bonus payout per book: {total_bonus_payout / bonus_count:.2f}x')
    print(f'Average bonus payout per FREE SPIN: {total_bonus_payout / (bonus_count * 7):.2f}x')
