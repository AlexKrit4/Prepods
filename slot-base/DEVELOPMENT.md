# Stake Slot - Development Guide

## Project Overview

This is a complete base slot game project following Stake Engine Web SDK, Math SDK, and RGS documentation.

## Architecture Summary

```
┌─────────────────────────────────────────────────────────┐
│                    Stake Slot Base Game                 │
├─────────────────────────────────────────────────────────┤
│                                                         │
│  Frontend (Svelte + PixiJS)                            │
│  ├── Game Component (main orchestrator)                │
│  ├── Board (5x3 display)                               │
│  ├── Symbols (visual display)                          │
│  ├── UI (Balance, Bet, Spin Button, Win Display)       │
│  └── Event System (EventEmitter for sync)              │
│                                                         │
│  Game Logic Layer                                      │
│  ├── BookEvents (from RGS: reveal, setWin, finalWin)  │
│  ├── EmitterEvents (component communication)          │
│  ├── GameState (balance, bet, board, etc.)            │
│  └── Symbols & Payouts (10 symbols defined)           │
│                                                         │
│  Backend/Math Layer                                    │
│  ├── Math SDK Config (symbol definitions, payouts)    │
│  ├── Win Calculation (middle row match = win)         │
│  └── Book Selection (which game outcome to show)      │
│                                                         │
│  API Layer                                             │
│  └── RGS Client (Authenticate, Play, EndRound)        │
│      (Currently mocked for demo)                       │
│                                                         │
└─────────────────────────────────────────────────────────┘
```

## Components Breakdown

### 1. Game.svelte (Main Component)

- **Role**: Orchestrates the entire game flow
- **Responsibilities**:
  - Initialize game state with balance from RGS
  - Handle spin button clicks
  - Manage balance and bet state
  - Coordinate between RGS calls and UI updates
  - Display win animations

**Key Flow**:

```
User clicks SPIN
    ↓
Validate bet amount
    ↓
Deduct bet from balance
    ↓
Call RGS.Play()
    ↓
Play BookEvents in sequence
    ↓
Display board
    ↓
Display win (if any)
    ↓
Update balance
```

### 2. Board.svelte

- **Role**: Displays the 5x3 board
- **Props**:
  - `board`: Current board state
  - `isSpinning`: Animation flag

### 3. Symbol.svelte

- **Role**: Displays individual symbol
- **Props**:
  - `name`: Symbol name (H1-H5, L1-L5)
- **Visual**: Color-coded by symbol type

### 4. SpinButton.svelte

- **Role**: Spin action button
- **States**:
  - Normal (clickable)
  - Spinning (disabled, animated)
  - Disabled (insufficient balance)

### 5. BalanceDisplay.svelte

- **Role**: Shows current player balance

### 6. BetControl.svelte

- **Role**: Control bet amount
- **Features**:
  - Inc/Dec buttons
  - Max bet button
  - Direct input validation

### 7. WinDisplay.svelte

- **Role**: Animate and display win amount
- **Auto-dismisses**: After 3 seconds

## Game Logic Layer

### EventEmitter (eventEmitter.ts)

Event-driven architecture for component communication:

```typescript
// Broadcast (sync)
eventEmitter.broadcast({
  type: "boardReveal",
  board: newBoard,
});

// BroadcastAsync (wait for animations)
await eventEmitter.broadcastAsync({
  type: "winDisplay",
  amount: 100,
});

// Subscribe in component
eventEmitter.subscribe("winDisplay", (event) => {
  // Handle win animation
});
```

### BookEvents (bookEventHandlerMap.ts)

Sequence of events from RGS:

```typescript
{
  index: 0,
  type: 'reveal',           // Show board
  board: [...],
}
{
  index: 1,
  type: 'setTotalWin',      // Update total win amount
  amount: 50,
}
{
  index: 2,
  type: 'finalWin',         // Display final win
  amount: 50,
}
```

Handlers process these sequentially:

```typescript
playBookEvents(bookEvents)  // Plays in order
  → reveal bookEvent
  → await animations
  → setTotalWin bookEvent
  → finalWin bookEvent
  → spin complete
```

### GameState (stateGame.ts)

Central game state management:

```typescript
interface GameState {
  balance: number; // Player balance
  bet: number; // Current bet
  isSpinning: boolean; // Spin in progress
  currentBoard: Board; // Current board state
  totalWin: number; // Last spin win
}
```

## Symbols & Payouts

### High Paying (5 symbols)

| Symbol | Payout | Color         |
| ------ | ------ | ------------- |
| H1     | 50x    | Gold          |
| H2     | 40x    | Hot Pink      |
| H3     | 30x    | Deep Sky Blue |
| H4     | 25x    | Lime          |
| H5     | 20x    | Orange Red    |

### Low Paying (5 symbols)

| Symbol | Payout | Color           |
| ------ | ------ | --------------- |
| L1     | 2x     | Medium Purple   |
| L2     | 2x     | Light Sea Green |
| L3     | 1x     | Light Pink      |
| L4     | 1x     | Sky Blue        |
| L5     | 1x     | Burlywood       |

### Win Condition

**Middle row match**: All 5 symbols in the middle row (row index 1) must match.

Example winning board:

```
[L2] [H1] [L3] [L1] [L5]    Row 0
[H1] [H1] [H1] [H1] [H1]    Row 1 ← All H1 = WIN (50x bet)
[L3] [L5] [H4] [L1] [L4]    Row 2
```

## RGS Client (rgsClient.ts)

Currently a mock implementation. Replace with real API calls:

```typescript
// Authenticate - Get initial balance
const authResponse = await rgsClient.authenticate();
// Returns: { balance: { amount: 100, currency: 'USD' } }

// Play - Request spin from backend
const playResponse = await rgsClient.play(betAmount);
// Returns: { book: { events: [...] }, balance: {...} }

// EndRound - Finalize round (for integrity)
await rgsClient.endRound();
```

## Math Configuration (math_config.py)

Python configuration file defining:

- Symbol definitions
- Payout multipliers
- Board configuration
- Base game books
- Win calculation logic
- RTP (Return to Player) = 96%

To generate proper Math SDK files:

1. Use this config as input
2. Run Math SDK to generate lookup tables
3. Output: Books with calculated RTPs

## Development Flow

### 1. Setup

```bash
cd slot-base
npm install
npm run dev
```

### 2. Development

- Modify components in `src/components/`
- Update game logic in `src/game/`
- Test using Storybook (when integrated with full SDK)

### 3. Testing

Current features to test:

- ✅ Balance initialization
- ✅ Bet control (inc/dec/max)
- ✅ Spin button interaction
- ✅ Board display
- ✅ Win calculation (mock)
- ✅ Win animation
- ✅ Balance update after win

### 4. Integration Points (TODO)

#### Real RGS Integration

Replace mock in `rgsClient.ts`:

```typescript
async play(amount: number): Promise<PlayResponse> {
  // Replace with real API call
  const response = await fetch('https://rgs-api.stake.com/play', {
    method: 'POST',
    body: JSON.stringify({ amount, sessionId: this.sessionId }),
  });
  return response.json();
}
```

#### Real Math SDK

1. Generate proper books with Math SDK
2. Import into backend
3. Use in Play endpoint
4. Calculate actual RTP

#### PixiJS Graphics

Replace current CSS symbols with PixiJS:

- Sprite animations
- Reel spinning effects
- Symbol animations
- Particle effects

#### More Game Mechanics

- Free spins bonus
- Multiplier features
- Wild/Scatter symbols
- Cascading reels

## File Structure

```
slot-base/
├── package.json                 # Dependencies
├── vite.config.ts              # Build config
├── tsconfig.json               # TypeScript config
├── math_config.py              # Math SDK config
├── index.html                  # Entry HTML
├── src/
│   ├── main.ts                 # App entry point
│   ├── App.svelte              # Root component
│   ├── game/
│   │   ├── symbols.ts          # Symbol definitions
│   │   ├── stateGame.ts        # Game state logic
│   │   ├── eventEmitter.ts     # Event pub/sub
│   │   ├── bookEventHandlerMap.ts  # BookEvent handlers
│   │   └── rgsClient.ts        # RGS client (mock)
│   ├── components/
│   │   ├── Game.svelte         # Main orchestrator
│   │   ├── Board.svelte        # Board display
│   │   ├── Symbol.svelte       # Symbol display
│   │   ├── SpinButton.svelte   # Spin button
│   │   ├── BalanceDisplay.svelte   # Balance UI
│   │   ├── BetControl.svelte   # Bet UI
│   │   └── WinDisplay.svelte   # Win animation
│   └── types/
│       └── index.ts            # TypeScript types
└── README.md                   # This file
```

## Next Steps for Production

1. **Backend Setup**
   - Deploy Math SDK
   - Create RGS backend
   - Implement proper book selection with RTP

2. **Frontend Enhancements**
   - Add PixiJS for better graphics
   - Implement proper animations
   - Add sound effects
   - Add more game mechanics (bonus, free spins)

3. **Testing**
   - Unit tests for game logic
   - Integration tests with RGS
   - E2E tests for game flow

4. **Deployment**
   - Build frontend
   - Upload to Stake Engine
   - Configure DNS/hosting
   - Go live on stake.com

## Key Concepts from Documentation

### BookEvents Pattern

- Sequence of events from RGS determines game behavior
- Order matters (must spin before win)
- Handlers process sequentially
- Used for testing in Storybook

### EmitterEvents Pattern

- Component-to-component communication
- Async handlers wait for animations
- Decouples UI from business logic
- Follows Single Responsibility Principle

### EventEmitter

- Pub/Sub pattern
- broadcast() for sync events
- broadcastAsync() for animation waits
- subscribe() to listen

### Game State

- Single source of truth
- Updated after each spin
- Validated before accepting bets
- Persisted between spins

## Questions?

Refer to the main documentation:

- [Web SDK Documentation](../README.md)
- [Math SDK Documentation](<../README%20(1).md>)
- [RGS SDK Documentation](<../README%20(2).md>)
