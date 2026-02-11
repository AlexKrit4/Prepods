# Project Structure & Quick Reference

```
slot-base/
│
├── 📄 index.html              # App entry point
├── 📄 package.json            # Dependencies
├── 📄 vite.config.ts          # Build configuration
├── 📄 tsconfig.json           # TypeScript configuration
├── 📄 math_config.py          # Math SDK configuration (Python)
├── 📄 .gitignore              # Git ignore rules
│
├── 📘 README_SLOT.md          # Quick start guide
├── 📘 DEVELOPMENT.md          # Development guide (detailed)
├── 📘 EXAMPLES.md             # Code examples & patterns
├── 📘 DEPLOYMENT.md           # Deployment to Stake Engine
│
└── src/                       # Source code
    │
    ├── 📄 main.ts            # App initialization
    ├── 🎨 App.svelte         # Root component
    │
    ├── game/                 # Game logic layer
    │   ├── 📄 symbols.ts           # 10 symbols definition
    │   ├── 📄 stateGame.ts         # Game state management
    │   ├── 📄 eventEmitter.ts      # Event pub/sub system
    │   ├── 📄 bookEventHandlerMap.ts   # BookEvent handlers
    │   └── 📄 rgsClient.ts         # RGS API client (mock)
    │
    ├── components/           # UI components (Svelte)
    │   ├── 🎨 Game.svelte           # Main orchestrator
    │   ├── 🎨 Board.svelte          # 5x3 board display
    │   ├── 🎨 Symbol.svelte         # Individual symbol
    │   ├── 🎨 SpinButton.svelte     # Spin action button
    │   ├── 🎨 BalanceDisplay.svelte # Balance display
    │   ├── 🎨 BetControl.svelte     # Bet amount controls
    │   └── 🎨 WinDisplay.svelte     # Win animation
    │
    └── types/               # TypeScript definitions
        └── 📄 index.ts     # All type definitions
```

## Quick Navigation

### For Understanding Architecture

1. Start: [README_SLOT.md](README_SLOT.md) - 5 min overview
2. Deep dive: [DEVELOPMENT.md](DEVELOPMENT.md) - Architecture & patterns
3. Examples: [EXAMPLES.md](EXAMPLES.md) - Code patterns

### For Development

1. Check: [src/components/Game.svelte](src/components/Game.svelte) - Main flow
2. Learn: [src/game/](src/game/) - Game logic
3. Modify: [src/components/](src/components/) - UI changes

### For Deployment

1. Read: [DEPLOYMENT.md](DEPLOYMENT.md) - Full deployment guide

### For Integration

1. Update: [src/game/rgsClient.ts](src/game/rgsClient.ts) - Real API calls
2. Update: [math_config.py](math_config.py) - Math configuration
3. Configure: Query string parameters from Stake Engine

## Key Files Explained

### Core Game Logic

#### [src/game/symbols.ts](src/game/symbols.ts)

Defines all 10 symbols with payouts:

- H1-H5: High paying (50x, 40x, 30x, 25x, 20x)
- L1-L5: Low paying (2x, 2x, 1x, 1x, 1x)

#### [src/game/stateGame.ts](src/game/stateGame.ts)

Central game state:

- `balance`: Player balance
- `bet`: Current bet
- `isSpinning`: Spin in progress
- `currentBoard`: 5x3 board state
- `totalWin`: Last win amount

#### [src/game/eventEmitter.ts](src/game/eventEmitter.ts)

Event system for component communication:

- `broadcast()`: Sync events
- `broadcastAsync()`: Wait for async operations
- `subscribe()`: Listen to events

#### [src/game/bookEventHandlerMap.ts](src/game/bookEventHandlerMap.ts)

Processes RGS bookEvents:

- `reveal`: Show board
- `setTotalWin`: Update win amount
- `finalWin`: Display win

#### [src/game/rgsClient.ts](src/game/rgsClient.ts)

API client (currently mocked):

- `authenticate()`: Get initial balance
- `play()`: Request spin
- `endRound()`: Finalize round

### UI Components

#### [src/components/Game.svelte](src/components/Game.svelte)

Main orchestrator:

- Initializes game state
- Handles spin flow
- Coordinates all components
- Manages balance/bet state

#### [src/components/Board.svelte](src/components/Board.svelte)

Displays 5x3 board with symbols

#### [src/components/Symbol.svelte](src/components/Symbol.svelte)

Individual symbol with color coding

#### [src/components/SpinButton.svelte](src/components/SpinButton.svelte)

Spin button with states (normal, spinning, disabled)

#### [src/components/BalanceDisplay.svelte](src/components/BalanceDisplay.svelte)

Shows current player balance

#### [src/components/BetControl.svelte](src/components/BetControl.svelte)

Bet amount controls (inc/dec/max buttons)

#### [src/components/WinDisplay.svelte](src/components/WinDisplay.svelte)

Win animation (auto-dismisses after 3s)

### Configuration & Types

#### [src/types/index.ts](src/types/index.ts)

All TypeScript types:

- `SymbolConfig`, `BoardPosition`, `Board`
- `BookEvent`, `RevealBookEvent`, `SetTotalWinBookEvent`, `FinalWinBookEvent`
- `EmitterEvent`, `BoardRevealEvent`, `SpinCompleteEvent`, `WinDisplayEvent`
- `GameState`, `AuthenticateResponse`, `PlayResponse`

#### [math_config.py](math_config.py)

Math SDK configuration:

- Symbol definitions
- Payout multipliers
- Board config
- Base game books
- Win calculation logic

### Build Configuration

#### [vite.config.ts](vite.config.ts)

Vite build configuration

#### [tsconfig.json](tsconfig.json)

TypeScript compilation settings

#### [package.json](package.json)

Dependencies and scripts:

- `dev`: Development server
- `build`: Production build
- `preview`: Preview production build

## Event Flow Diagram

```
User Click SPIN
    ↓
Game.svelte handles click
    ↓
Validate bet & balance
    ↓
Deduct bet from balance
    ↓
Call rgsClient.play(bet)
    ↓
RGS returns playResponse with bookEvents
    ↓
playBookEvents() processes in sequence:
    ├─ reveal bookEvent
    │  └─ eventEmitter.broadcastAsync('boardReveal')
    │     └─ Board.svelte shows board with animation
    │
    ├─ setTotalWin bookEvent
    │  └─ eventEmitter.broadcast('totalWinUpdate')
    │
    └─ finalWin bookEvent
       └─ eventEmitter.broadcastAsync('winDisplay')
          └─ WinDisplay.svelte shows animation
    ↓
Update game state
    ├─ currentBoard = new board
    ├─ balance = new balance
    └─ totalWin = win amount
    ↓
User can spin again
```

## Data Flow

```
RGS Backend
    ↓ (playResponse)
    ├─ book.events (BookEvent[])
    │  ├─ reveal
    │  ├─ setTotalWin
    │  └─ finalWin
    │
    └─ balance (updated balance)

    ↓
bookEventHandlerMap
    ├─ Processes each event
    ├─ Broadcasts emitterEvents

    ↓
eventEmitter
    ├─ Subscribers notified

    ↓
Components
    ├─ Board: Show new symbols
    ├─ WinDisplay: Animate win
    ├─ BalanceDisplay: Update balance

    ↓
gameState
    ├─ currentBoard
    ├─ balance
    ├─ totalWin
```

## Development Workflow

### Adding a Feature

1. **Define Types** → [src/types/index.ts](src/types/index.ts)
2. **Add Logic** → [src/game/](src/game/)
3. **Create Component** → [src/components/](src/components/)
4. **Update Main Game** → [src/components/Game.svelte](src/components/Game.svelte)
5. **Test** → `npm run dev`

### Example: Add Free Spins

1. Add `FreeSpinBookEvent` type to [src/types/index.ts](src/types/index.ts)
2. Add `freeSpinTriggered` handler to [src/game/bookEventHandlerMap.ts](src/game/bookEventHandlerMap.ts)
3. Create [src/components/FreeSpinCounter.svelte](src/components/FreeSpinCounter.svelte)
4. Import & add to [src/components/Game.svelte](src/components/Game.svelte)
5. Update [math_config.py](math_config.py) with free spin logic

## Common Tasks

### Change a Symbol's Payout

```typescript
// src/game/symbols.ts
const highPaySymbols = [
  { name: "H1", type: "high", payout: 100, color: "#FFD700" }, // ← change this
];
```

### Add a New BookEvent Type

```typescript
// src/types/index.ts
export interface MyCustomBookEvent extends BookEvent {
  type: "myEvent";
  customData: any;
}

// src/game/bookEventHandlerMap.ts
export const bookEventHandlerMap = {
  myEvent: async (event: MyCustomBookEvent) => {
    // Handle the event
  },
};
```

### Update UI Style

```svelte
<!-- src/components/Game.svelte -->
<style>
  .game-container {
    background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
    /* ← modify styles here */
  }
</style>
```

## Testing Checklist

- [ ] Load game without errors
- [ ] Balance displays correctly
- [ ] Bet controls work (inc/dec/max)
- [ ] Spin button responsive
- [ ] Board displays 5x3 grid
- [ ] Win calculation correct
- [ ] Win animation smooth
- [ ] Balance updates after win
- [ ] Can't spin with insufficient balance
- [ ] Multiple spins work

## Resources

- [Web SDK Docs](../README.md)
- [Math SDK Docs](<../README%20(1).md>)
- [RGS SDK Docs](<../README%20(2).md>)
- [Stake Engine](https://engine.stake.com/)
- [Svelte Docs](https://svelte.dev/)
- [Vite Docs](https://vitejs.dev/)
- [TypeScript Docs](https://www.typescriptlang.org/)
