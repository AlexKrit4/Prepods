# Stake Slot - Base Game

A basic slot game built according to Stake Engine Web SDK documentation.

## Features

- **10 Symbols**: 5 high-paying symbols (H1-H5) and 5 low-paying symbols (L1-L5)
- **5x3 Board**: 5 reels with 3 rows
- **Balance & Bet System**: Display current balance and control bet amount
- **SPIN Button**: Initiate game rounds
- **Win Animation**: Display and animate wins
- **RGS Integration**: Mock RGS client for demo (can be replaced with real API)

## Architecture

Following Stake Engine Web SDK patterns:

### Game Flow

1. **BookEvents** - Sequence of events from RGS (reveal, setTotalWin, finalWin)
2. **EmitterEvents** - Component communication (boardReveal, spinComplete, winDisplay)
3. **EventEmitter** - Pub/Sub pattern for component synchronization

### File Structure

```
src/
├── game/
│   ├── symbols.ts          # Symbol definitions & payouts
│   ├── stateGame.ts        # Game state management
│   ├── eventEmitter.ts     # Event pub/sub system
│   ├── bookEventHandlerMap.ts  # Book event handlers
│   └── rgsClient.ts        # Mock RGS client
├── components/
│   ├── Game.svelte         # Main game component
│   ├── Board.svelte        # 5x3 board display
│   ├── Symbol.svelte       # Individual symbol
│   ├── SpinButton.svelte   # Spin button
│   ├── BalanceDisplay.svelte  # Balance display
│   ├── BetControl.svelte   # Bet control UI
│   └── WinDisplay.svelte   # Win animation
└── types/
    └── index.ts            # TypeScript types
```

## Symbol Payouts

**High Paying (5):**

- H1: 50x
- H2: 40x
- H3: 30x
- H4: 25x
- H5: 20x

**Low Paying (5):**

- L1, L2: 2x
- L3, L4, L5: 1x

## Win Condition

Middle row match = 5-of-a-kind win (all symbols in middle row must match)

## Installation & Development

```bash
# Install dependencies
npm install

# Run dev server
npm run dev

# Build for production
npm run build
```

## Next Steps

To complete the integration:

1. **Replace mock RGS client** with real API calls to Stake Engine
2. **Implement Math SDK** for proper game logic and payout calculations
3. **Add animations** using PixiJS or Spine
4. **Add more game mechanics** (bonus rounds, free spins, etc.)
5. **Deploy to Stake Engine**
