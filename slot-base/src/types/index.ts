// Symbol types
export interface SymbolConfig {
  name: string;
  type: 'high' | 'low';
  payout: number; // Payout multiplier (e.g., 10, 5, 2)
  color: string;
}

// Game board
export interface BoardPosition {
  name: string;
}

export type Board = BoardPosition[][];

// Book Event - from RGS
export interface BookEvent {
  index: number;
  type: string;
  [key: string]: any;
}

export interface RevealBookEvent extends BookEvent {
  type: 'reveal';
  board: Board;
}

export interface SetTotalWinBookEvent extends BookEvent {
  type: 'setTotalWin';
  amount: number;
}

export interface FinalWinBookEvent extends BookEvent {
  type: 'finalWin';
  amount: number;
}

// Emitter Event - for component communication
export interface EmitterEvent {
  type: string;
  [key: string]: any;
}

export interface BoardRevealEvent extends EmitterEvent {
  type: 'boardReveal';
  board: Board;
}

export interface SpinCompleteEvent extends EmitterEvent {
  type: 'spinComplete';
}

export interface WinDisplayEvent extends EmitterEvent {
  type: 'winDisplay';
  amount: number;
}

// Game state
export interface GameState {
  balance: number;
  bet: number;
  isSpinning: boolean;
  currentBoard: Board | null;
  totalWin: number;
}

// RGS Response
export interface AuthenticateResponse {
  balance: {
    amount: number;
    currency: string;
  };
  [key: string]: any;
}

export interface PlayResponse {
  book: {
    id: number;
    events: BookEvent[];
    payoutMultiplier: number;
  };
  balance: {
    amount: number;
    currency: string;
  };
}
