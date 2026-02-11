import type { AuthenticateResponse, PlayResponse } from '../types/index';

// Import pre-generated books from Math SDK
import sampleBooks from './books.json';

interface Book {
  id: number;
  payoutMultiplier: number;
  events: Array<{
    index: number;
    type: string;
    board?: Array<Array<{ name: string }>>;
    amount?: number;
    [key: string]: unknown;
  }>;
  baseGameWins: number;
  freeGameWins: number;
}

// RGS Client using pre-generated books from Math SDK
export class RGSClient {
  private apiUrl: string;
  private currentBalance: number = 100;
  private books: Book[] = sampleBooks as Book[];
  private currentBookIndex: number = 0;

  constructor(apiUrl: string = 'https://api.stake.com') {
    this.apiUrl = apiUrl;
    // Shuffle books for variety
    this.shuffleBooks();
  }

  private shuffleBooks(): void {
    for (let i = this.books.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [this.books[i], this.books[j]] = [this.books[j], this.books[i]];
    }
  }

  private getNextBook(): Book {
    const book = this.books[this.currentBookIndex];
    this.currentBookIndex = (this.currentBookIndex + 1) % this.books.length;
    
    // Reshuffle when we've gone through all books
    if (this.currentBookIndex === 0) {
      this.shuffleBooks();
    }
    
    return book;
  }

  async authenticate(): Promise<AuthenticateResponse> {
    this.currentBalance = 100;
    this.currentBookIndex = 0;
    this.shuffleBooks();
    
    return {
      balance: {
        amount: this.currentBalance,
        currency: 'USD',
      },
      sessionId: 'demo-session-123',
    };
  }

  async play(amount: number): Promise<PlayResponse> {
    // Get next pre-generated book
    const book = this.getNextBook();
    
    // Calculate actual win based on bet amount
    const winAmount = book.payoutMultiplier * amount;
    
    // Update balance
    this.currentBalance = this.currentBalance - amount + winAmount;

    // Return formatted response with the book
    return {
      book: {
        id: book.id,
        events: book.events.map(event => ({
          ...event,
          // Scale amounts by bet
          amount: event.amount !== undefined ? event.amount * amount : undefined,
        })),
        payoutMultiplier: book.payoutMultiplier,
      },
      balance: {
        amount: this.currentBalance,
        currency: 'USD',
      },
    };
  }

  async endRound(): Promise<{ success: boolean }> {
    return { success: true };
  }
  
  getBalance(): number {
    return this.currentBalance;
  }
}

export const rgsClient = new RGSClient();
