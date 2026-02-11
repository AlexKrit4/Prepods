import type { Board, GameState } from '../types/index';

// Initialize empty board (5 reels x 3 rows)
export const initializeBoard = (): Board => {
  return [
    [{ name: 'L1' }, { name: 'L2' }, { name: 'L3' }],
    [{ name: 'L1' }, { name: 'L2' }, { name: 'L3' }],
    [{ name: 'L1' }, { name: 'L2' }, { name: 'L3' }],
    [{ name: 'L1' }, { name: 'L2' }, { name: 'L3' }],
    [{ name: 'L1' }, { name: 'L2' }, { name: 'L3' }],
  ];
};

// Initialize game state
export const initializeGameState = (balance: number): GameState => {
  return {
    balance,
    bet: 1,
    isSpinning: false,
    currentBoard: initializeBoard(),
    totalWin: 0,
  };
};

// Update balance
export const updateBalance = (currentBalance: number, change: number): number => {
  return Math.max(0, currentBalance + change);
};

// Validate bet
export const isValidBet = (bet: number, balance: number): boolean => {
  return bet > 0 && bet <= balance;
};

// Calculate win (simple line matching for demo)
export const calculateWinAmount = (board: Board, bet: number): number => {
  // For demo: check middle row for matching symbols
  const middleRow = board.map((col) => col[1]?.name || '');
  
  // If all 5 symbols match, it's a win
  if (middleRow[0] && middleRow.every((symbol) => symbol === middleRow[0])) {
    // Get payout multiplier from symbol
    const symbolName = middleRow[0];
    const payoutMap: Record<string, number> = {
      H1: 50,
      H2: 40,
      H3: 30,
      H4: 25,
      H5: 20,
      L1: 2,
      L2: 2,
      L3: 1,
      L4: 1,
      L5: 1,
    };
    
    return (payoutMap[symbolName] || 1) * bet;
  }
  
  return 0;
};
