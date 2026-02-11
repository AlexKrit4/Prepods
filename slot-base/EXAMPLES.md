# Code Examples & Implementation Guide

## Event Emitter Usage

### Example 1: Broadcasting a Board Reveal

```typescript
// In bookEventHandlerMap.ts
export const bookEventHandlerMap = {
  reveal: async (bookEvent: BookEvent) => {
    const revealEvent = bookEvent as RevealBookEvent;

    // Async broadcast - waits for animation to complete
    await eventEmitter.broadcastAsync({
      type: "boardReveal",
      board: revealEvent.board,
    });
  },
};

// In Board.svelte component
export let board: Board;

onMount(() => {
  context.eventEmitter.subscribe("boardReveal", async (event) => {
    board = event.board;
    // Play animation
    await playSpinAnimation();
  });
});
```

### Example 2: Win Display Flow

```typescript
// Handler broadcasts win
eventEmitter.broadcastAsync({
  type: 'winDisplay',
  amount: 100,
});

// Component receives and animates
let winAmount = 0;
let showWin = false;

context.eventEmitter.subscribe('winDisplay', async (event) => {
  winAmount = event.amount;
  showWin = true;

  // Wait for animation
  await new Promise(resolve => setTimeout(resolve, 2000));

  showWin = false;
});

// In template
{#if showWin}
  <div class="win-animation" transition:scale>
    Win: ${winAmount}
  </div>
{/if}
```

## Game State Management

### Example: Full Spin Cycle

```typescript
// Current state
let gameState = {
  balance: 100,
  bet: 5,
  isSpinning: false,
  currentBoard: null,
  totalWin: 0,
};

// Handle spin click
const handleSpin = async () => {
  // Validate
  if (!isValidBet(gameState.bet, gameState.balance)) return;

  gameState.isSpinning = true;

  // Step 1: Deduct bet
  gameState.balance -= gameState.bet;

  // Step 2: Request from RGS
  const response = await rgsClient.play(gameState.bet);

  // Step 3: Update board
  gameState.currentBoard = response.book.events[0].board;

  // Step 4: Play book events (handles all animations)
  await playBookEvents(response.book.events);

  // Step 5: Update balance and win
  gameState.totalWin = response.book.payoutMultiplier * gameState.bet;
  gameState.balance = response.balance.amount;

  gameState.isSpinning = false;
};
```

## Extending with New Symbols

### Step 1: Add to symbols.ts

```typescript
const allSymbols = [
  // Existing symbols...
  {
    name: "SPECIAL",
    type: "high",
    payout: 100,
    color: "#FF00FF", // Magenta
  },
];
```

### Step 2: Add to math_config.py

```python
SYMBOLS = {
    # ... existing ...
    'SPECIAL': {'name': 'SPECIAL', 'type': 'high', 'payout': 100},
}
```

### Step 3: Update Math SDK

- Regenerate books with new symbol
- Update RTP calculations

## Extending with New Game Mechanics

### Example: Add Free Spins Bonus

#### 1. Add BookEvent Type

```typescript
// types/index.ts
export interface FreeSpin BookEvent extends BookEvent {
  type: 'freeSpinTriggered';
  freeSpinsAwarded: number;
}
```

#### 2. Add Handler

```typescript
// bookEventHandlerMap.ts
export const bookEventHandlerMap = {
  ...existing,
  freeSpinTriggered: async (bookEvent: BookEvent) => {
    const event = bookEvent as FreeSpinBookEvent;

    eventEmitter.broadcast({
      type: "freeSpinShow",
      count: event.freeSpinsAwarded,
    });

    await eventEmitter.broadcastAsync({
      type: "freeSpinAnimation",
    });
  },
};
```

#### 3. Add Component

```svelte
<!-- FreeSpinCounter.svelte -->
<script>
  let freeSpinsRemaining = 0;

  onMount(() => {
    eventEmitter.subscribe('freeSpinShow', (event) => {
      freeSpinsRemaining = event.count;
    });
  });
</script>

<div class="free-spin-display">
  Free Spins: {freeSpinsRemaining}
</div>
```

#### 4. Update Game.svelte

```svelte
<script>
  import FreeSpinCounter from './FreeSpinCounter.svelte';
</script>

<div class="game-content">
  <FreeSpinCounter />
  <!-- ... -->
</div>
```

## Testing with Storybook Integration

### Create Component Story

```typescript
// stories/Game.stories.svelte
import { Meta, StoryObj } from "@storybook/svelte";
import Game from "../Game.svelte";

const meta = {
  component: Game,
  title: "Components/Game",
} satisfies Meta<Game>;

export default meta;
type Story = StoryObj<typeof meta>;

export const DefaultGame: Story = {
  render: () => ({
    Component: Game,
  }),
};
```

### Test BookEvent

```typescript
// stories/BookEvent.stories.svelte
export const TestReveal: Story = {
  render: () => ({
    Component: Game,
    props: {
      testBookEvent: {
        type: "reveal",
        board: mockBoard,
      },
    },
  }),
};
```

## Real RGS Integration

### Replace Mock Client

```typescript
// rgsClient.ts
export class RGSClient {
  async authenticate(): Promise<AuthenticateResponse> {
    const response = await fetch(`${this.apiUrl}/authenticate`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        clientId: this.clientId,
        token: this.sessionToken,
      }),
    });

    return response.json();
  }

  async play(amount: number, mode = "base"): Promise<PlayResponse> {
    const response = await fetch(`${this.apiUrl}/play`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({
        amount,
        mode,
        sessionId: this.sessionId,
      }),
    });

    return response.json();
  }
}
```

### Configure Query String Parameters

```typescript
// Get session from URL query string
const params = new URLSearchParams(window.location.search);
const token = params.get("token");
const jurisdiction = params.get("jurisdiction");
const social = params.get("social") === "true";

// Initialize RGS client
const rgsClient = new RGSClient({
  url: window.location.href,
  token,
  jurisdiction,
});
```

## Performance Optimization

### Memoization

```typescript
import { derived } from "svelte/store";

// Prevent unnecessary recalculations
const calculatedWin = derived([board, bet], ([$board, $bet]) =>
  calculateWinAmount($board, $bet),
);
```

### Event Unsubscribe

```svelte
<script>
  let unsubscribe: () => void;

  onMount(() => {
    unsubscribe = eventEmitter.subscribe('boardReveal', handler);

    return () => unsubscribe?.();
  });
</script>
```

### Lazy Load Components

```svelte
<script>
  const FreeSpinCounter = lazy(() => import('./FreeSpinCounter.svelte'));
</script>

<Suspense>
  <FreeSpinCounter />
</Suspense>
```

## Error Handling

### Add Error State

```typescript
// Game.svelte
let error: string | null = null;

const handleSpin = async () => {
  try {
    // ... spin logic
  } catch (err) {
    error = `Spin failed: ${err.message}`;
    gameState.balance += gameState.bet; // Refund bet
  }
};
```

### Network Error Handling

```typescript
async authenticate() {
  try {
    const response = await fetch(`${this.apiUrl}/authenticate`);
    if (!response.ok) {
      throw new Error(`Auth failed: ${response.status}`);
    }
    return response.json();
  } catch (err) {
    console.error('Authentication error:', err);
    throw err;
  }
}
```

## Analytics Integration

### Track Events

```typescript
const trackEvent = (eventName: string, data: any) => {
  if (window.gtag) {
    window.gtag("event", eventName, data);
  }
};

// Usage
const handleSpin = async () => {
  trackEvent("spin", {
    bet: gameState.bet,
    balance: gameState.balance,
  });

  // ... spin logic

  trackEvent("spin_result", {
    win: gameState.totalWin,
    isWin: gameState.totalWin > 0,
  });
};
```

## Localization Support

### Add i18n

```typescript
// i18n.ts
const messages = {
  en: {
    spin: "SPIN",
    balance: "Balance",
    bet: "Bet",
    win: "WIN",
  },
  es: {
    spin: "GIRAR",
    balance: "Saldo",
    bet: "Apuesta",
    win: "GANANCIA",
  },
};

export const t = (key: string, lang = "en") => messages[lang][key];
```

### Use in Components

```svelte
<button>{t('spin', lang)}</button>
```

## Currency Formatting

```typescript
// formatCurrency.ts
export const formatCurrency = (
  amount: number,
  currency = 'USD',
  decimals = 2
): string => {
  return new Intl.NumberFormat('en-US', {
    style: 'currency',
    currency,
    minimumFractionDigits: decimals,
  }).format(amount);
};

// Usage
{balance.toFixed(2)} → ${formatCurrency(balance)}
```
