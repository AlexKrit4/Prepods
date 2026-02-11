import type { SymbolConfig } from '../types/index';

// High paying symbols (5)
const highPaySymbols: SymbolConfig[] = [
  {
    name: 'H1',
    type: 'high',
    payout: 50,
    color: '#FFD700', // Gold
  },
  {
    name: 'H2',
    type: 'high',
    payout: 40,
    color: '#FF69B4', // Hot Pink
  },
  {
    name: 'H3',
    type: 'high',
    payout: 30,
    color: '#00BFFF', // Deep Sky Blue
  },
  {
    name: 'H4',
    type: 'high',
    payout: 25,
    color: '#00FF00', // Lime
  },
  {
    name: 'H5',
    type: 'high',
    payout: 20,
    color: '#FF4500', // Orange Red
  },
];

// Low paying symbols (5)
const lowPaySymbols: SymbolConfig[] = [
  {
    name: 'L1',
    type: 'low',
    payout: 2,
    color: '#9370DB', // Medium Purple
  },
  {
    name: 'L2',
    type: 'low',
    payout: 2,
    color: '#20B2AA', // Light Sea Green
  },
  {
    name: 'L3',
    type: 'low',
    payout: 1,
    color: '#FFB6C1', // Light Pink
  },
  {
    name: 'L4',
    type: 'low',
    payout: 1,
    color: '#87CEEB', // Sky Blue
  },
  {
    name: 'L5',
    type: 'low',
    payout: 1,
    color: '#DEB887', // Burlywood
  },
];

export const allSymbols = [...highPaySymbols, ...lowPaySymbols];

export const getSymbolConfig = (symbolName: string): SymbolConfig | undefined => {
  return allSymbols.find((s) => s.name === symbolName);
};

export const getSymbolPayout = (symbolName: string): number => {
  return getSymbolConfig(symbolName)?.payout ?? 0;
};

export const getSymbolColor = (symbolName: string): string => {
  return getSymbolConfig(symbolName)?.color ?? '#CCCCCC';
};
