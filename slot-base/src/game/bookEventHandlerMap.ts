import type { BookEvent, RevealBookEvent, SetTotalWinBookEvent, FinalWinBookEvent } from '../types/index';
import { eventEmitter } from './eventEmitter';

export type BookEventHandler = (bookEvent: BookEvent) => Promise<void>;

export const bookEventHandlerMap: Record<string, BookEventHandler> = {
  // Reveal event - show the board spin
  reveal: async (bookEvent: BookEvent) => {
    const revealEvent = bookEvent as RevealBookEvent;
    
    // Broadcast board reveal animation
    await eventEmitter.broadcastAsync({
      type: 'boardReveal',
      board: revealEvent.board,
    });
  },

  // Set total win amount
  setTotalWin: async (bookEvent: BookEvent) => {
    const setWinEvent = bookEvent as SetTotalWinBookEvent;
    
    eventEmitter.broadcast({
      type: 'totalWinUpdate',
      amount: setWinEvent.amount,
    });
  },

  // Final win display
  finalWin: async (bookEvent: BookEvent) => {
    const finalWinEvent = bookEvent as FinalWinBookEvent;
    
    if (finalWinEvent.amount > 0) {
      await eventEmitter.broadcastAsync({
        type: 'winDisplay',
        amount: finalWinEvent.amount,
      });
    }

    // Spin complete
    eventEmitter.broadcast({
      type: 'spinComplete',
    });
  },
};

// Play book events in sequence
export async function playBookEvents(bookEvents: BookEvent[]): Promise<void> {
  for (const bookEvent of bookEvents) {
    const handler = bookEventHandlerMap[bookEvent.type];
    if (handler) {
      await handler(bookEvent);
    }
  }
}
