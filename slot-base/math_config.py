"""
Stake Slot - Base Game Math Configuration

This module defines the game rules, symbol payouts, and game mechanics
for the base slot game according to Stake Engine Math SDK.
"""

# Symbol definitions
SYMBOLS = {
    # High paying symbols
    'H1': {'name': 'H1', 'type': 'high', 'payout': 50},
    'H2': {'name': 'H2', 'type': 'high', 'payout': 40},
    'H3': {'name': 'H3', 'type': 'high', 'payout': 30},
    'H4': {'name': 'H4', 'type': 'high', 'payout': 25},
    'H5': {'name': 'H5', 'type': 'high', 'payout': 20},
    # Low paying symbols
    'L1': {'name': 'L1', 'type': 'low', 'payout': 2},
    'L2': {'name': 'L2', 'type': 'low', 'payout': 2},
    'L3': {'name': 'L3', 'type': 'low', 'payout': 1},
    'L4': {'name': 'L4', 'type': 'low', 'payout': 1},
    'L5': {'name': 'L5', 'type': 'low', 'payout': 1},
}

# Board configuration
BOARD_CONFIG = {
    'reels': 5,
    'rows': 3,
    'all_symbols': list(SYMBOLS.keys()),
}

# Win lines configuration
# Win condition: Middle row match (all 5 symbols in middle row must match)
WIN_LINES = [
    [1, 1, 1, 1, 1],  # Middle row: positions 1 of each reel
]

# Base game books (simplified - replace with Math SDK generated)
BASE_BOOKS = [
    {
        'id': 1,
        'payoutMultiplier': 0.0,
        'events': [
            {
                'index': 0,
                'type': 'reveal',
                'board': [
                    [{'name': 'L2'}, {'name': 'L1'}, {'name': 'L4'}, {'name': 'H2'}, {'name': 'L1'}],
                    [{'name': 'H1'}, {'name': 'L5'}, {'name': 'L2'}, {'name': 'H3'}, {'name': 'L4'}],
                    [{'name': 'L3'}, {'name': 'L5'}, {'name': 'L3'}, {'name': 'H4'}, {'name': 'L4'}],
                ],
                'gameType': 'basegame',
            },
            {'index': 1, 'type': 'setTotalWin', 'amount': 0},
            {'index': 2, 'type': 'finalWin', 'amount': 0},
        ],
        'baseGameWins': 0.0,
    },
    {
        'id': 2,
        'payoutMultiplier': 50.0,
        'events': [
            {
                'index': 0,
                'type': 'reveal',
                'board': [
                    [{'name': 'H1'}, {'name': 'H1'}, {'name': 'H1'}, {'name': 'H1'}, {'name': 'H1'}],
                    [{'name': 'L1'}, {'name': 'L2'}, {'name': 'L3'}, {'name': 'L4'}, {'name': 'L5'}],
                    [{'name': 'L2'}, {'name': 'L3'}, {'name': 'L4'}, {'name': 'L5'}, {'name': 'L1'}],
                ],
                'gameType': 'basegame',
            },
            {'index': 1, 'type': 'setTotalWin', 'amount': 50},
            {'index': 2, 'type': 'finalWin', 'amount': 50},
        ],
        'baseGameWins': 50.0,
    },
]

# Game mechanics
class GameMechanics:
    """Game mechanics and calculations"""
    
    @staticmethod
    def calculate_win(board, bet_amount):
        """
        Calculate win for given board state.
        Win condition: Middle row (row 1) has all matching symbols
        """
        middle_row = [cell['name'] for cell in board[1]]
        
        # Check if all symbols in middle row match
        if middle_row and all(s == middle_row[0] for s in middle_row):
            symbol_name = middle_row[0]
            payout_multiplier = SYMBOLS[symbol_name]['payout']
            return payout_multiplier * bet_amount
        
        return 0
    
    @staticmethod
    def select_book(books, bet_amount):
        """
        Select a book based on game logic.
        In real implementation, this would use proper random selection
        with configured RTP (Return to Player percentage).
        """
        import random
        return random.choice(books)
    
    @staticmethod
    def get_symbol_distribution():
        """Get probability distribution for each symbol on reels"""
        # Equal distribution for demo (replace with proper distribution)
        all_symbols = list(SYMBOLS.keys())
        return {symbol: 1.0 / len(all_symbols) for symbol in all_symbols}


# Configuration
CONFIG = {
    'game_name': 'Stake Slot - Base',
    'version': '1.0.0',
    'rtp': 96.0,  # Return to Player percentage
    'volatility': 'medium',
    'max_bet': 100,
    'min_bet': 0.1,
    'board_config': BOARD_CONFIG,
    'symbols': SYMBOLS,
    'win_lines': WIN_LINES,
    'base_books': BASE_BOOKS,
}

if __name__ == '__main__':
    print("Stake Slot - Base Game Math Configuration")
    print(f"Symbols: {len(SYMBOLS)}")
    print(f"Board: {BOARD_CONFIG['reels']}x{BOARD_CONFIG['rows']}")
    print(f"RTP: {CONFIG['rtp']}%")
