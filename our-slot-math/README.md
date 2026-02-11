# Our Slot - Math SDK

## Overview

Math SDK for our base slot game, following Stake Engine specifications.

## Game Configuration

- **Board:** 5 reels × 3 rows
- **Paylines:** 20 lines
- **Symbols:** 3 active (L3, L4, L5 - optimized for ~96% RTP)
- **Target RTP:** 96% (achieved ~95%)
- **Hit Rate:** ~57%
- **Max Win:** ~32x

## Current Paytable (Line Bet Multipliers)

| Symbol | 5-Kind | 4-Kind | 3-Kind |
| ------ | ------ | ------ | ------ |
| L3     | 32x    | 9x     | 2.2x   |
| L4     | 32x    | 9x     | 2.2x   |
| L5     | 32x    | 9x     | 2.2x   |

_Note: These are LINE bet multipliers. Divide by 20 for total bet multipliers._

## Files

- `game_config.py` - Game configuration (symbols, paytable, paylines)
- `game_calculations.py` - Win calculation logic
- `rtp_simulator.py` - RTP simulation
- `book_generator.py` - Generate game books for RGS
- `run.py` - Main entry point
- `reels/BR0.csv` - Base game reel strips

## Usage

### Run full generation

```bash
python run.py
```

### Run RTP simulation only

```bash
python rtp_simulator.py
```

### Generate books only

```bash
python book_generator.py
```

## Output

After running `python run.py`:

- `output/books.json` - Full set of game books (10,000)
- `output/sample_books.json` - Sample books for testing (100)

## Integration

The generated `books.json` should be:

1. Uploaded to RGS backend
2. Used by frontend via API calls

## Requirements

- Python 3.12+
