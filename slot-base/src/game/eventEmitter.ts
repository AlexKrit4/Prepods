import type { EmitterEvent } from '../types/index';

type EmitterEventHandler = (event: EmitterEvent) => Promise<void> | void;

export class EventEmitter {
  private handlers: Map<string, EmitterEventHandler[]> = new Map();

  subscribe(eventType: string, handler: EmitterEventHandler): void {
    if (!this.handlers.has(eventType)) {
      this.handlers.set(eventType, []);
    }
    this.handlers.get(eventType)!.push(handler);
  }

  async broadcast(event: EmitterEvent): Promise<void> {
    const handlers = this.handlers.get(event.type) || [];
    for (const handler of handlers) {
      await handler(event);
    }
  }

  async broadcastAsync(event: EmitterEvent): Promise<void> {
    const handlers = this.handlers.get(event.type) || [];
    await Promise.all(handlers.map((handler) => Promise.resolve(handler(event))));
  }

  unsubscribe(eventType: string, handler: EmitterEventHandler): void {
    if (!this.handlers.has(eventType)) return;
    const handlers = this.handlers.get(eventType)!;
    const index = handlers.indexOf(handler);
    if (index > -1) {
      handlers.splice(index, 1);
    }
  }

  clear(eventType?: string): void {
    if (eventType) {
      this.handlers.delete(eventType);
    } else {
      this.handlers.clear();
    }
  }
}

export const eventEmitter = new EventEmitter();
