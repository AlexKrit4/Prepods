<script lang="ts">
  import { onMount, tick } from 'svelte';
  import type { GameState, Board } from '../types/index';
  import { initializeGameState, calculateWinAmount, isValidBet, updateBalance } from '../game/stateGame';
  import { eventEmitter } from '../game/eventEmitter';
  import { playBookEvents } from '../game/bookEventHandlerMap';
  import { rgsClient } from '../game/rgsClient';
  import BoardComp from './Board.svelte';
  import BalanceDisplay from './BalanceDisplay.svelte';
  import BetControl from './BetControl.svelte';
  import SpinButton from './SpinButton.svelte';
  import WinDisplay from './WinDisplay.svelte';

  let gameState: GameState = {
    balance: 0,
    bet: 1,
    isSpinning: false,
    currentBoard: null,
    totalWin: 0,
  };

  let displayWin = 0;
  let showWinAnimation = false;

  onMount(async () => {
    // Initialize game
    const authResponse = await rgsClient.authenticate();
    gameState = initializeGameState(authResponse.balance.amount);
  });

  const handleSpin = async () => {
    if (!isValidBet(gameState.bet, gameState.balance)) {
      alert('Invalid bet amount');
      return;
    }

    gameState.isSpinning = true;

    // Deduct bet from balance
    gameState.balance = updateBalance(gameState.balance, -gameState.bet);

    try {
      // Request spin from RGS
      const playResponse = await rgsClient.play(gameState.bet);

      // Update board and balance
      gameState.currentBoard = playResponse.book.events[0]?.board || gameState.currentBoard;
      gameState.balance = playResponse.balance.amount;

      // Play book events in sequence
      await playBookEvents(playResponse.book.events);

      // Update game state after win
      gameState.totalWin = playResponse.book.events
        .filter((e) => e.type === 'finalWin')
        .reduce((sum, e: any) => sum + (e.amount || 0), 0);

      if (gameState.totalWin > 0) {
        displayWin = gameState.totalWin;
        showWinAnimation = true;
        await tick();
        // Add win to balance
        gameState.balance = updateBalance(gameState.balance, gameState.totalWin);
      }
    } finally {
      gameState.isSpinning = false;
    }
  };

  const handleBetChange = (newBet: number) => {
    if (newBet > 0 && newBet <= gameState.balance) {
      gameState.bet = newBet;
    }
  };
</script>

<div class="game-container">
  <div class="game-header">
    <h1>Stake Slot - Base Game</h1>
  </div>

  <div class="game-content">
    <div class="left-panel">
      <BalanceDisplay balance={gameState.balance} />
      <BetControl bet={gameState.bet} maxBet={gameState.balance} onChange={handleBetChange} />
    </div>

    <div class="main-area">
      {#if gameState.currentBoard}
        <BoardComp board={gameState.currentBoard} isSpinning={gameState.isSpinning} />
      {/if}

      {#if showWinAnimation}
        <WinDisplay amount={displayWin} onComplete={() => (showWinAnimation = false)} />
      {/if}

      <SpinButton
        on:spin={handleSpin}
        disabled={gameState.isSpinning || !isValidBet(gameState.bet, gameState.balance)}
        isSpinning={gameState.isSpinning}
      />
    </div>

    <div class="right-panel">
      <div class="info">
        <p><strong>Current Bet:</strong> {gameState.bet}</p>
        <p><strong>Total Balance:</strong> {gameState.balance}</p>
        <p><strong>Last Win:</strong> {gameState.totalWin}</p>
      </div>
    </div>
  </div>
</div>

<style>
  :global(body) {
    margin: 0;
    padding: 0;
    background-color: #1a1a2e;
    color: #fff;
    font-family: Arial, sans-serif;
  }

  .game-container {
    width: 100%;
    height: 100vh;
    display: flex;
    flex-direction: column;
    background: linear-gradient(135deg, #1a1a2e 0%, #16213e 100%);
  }

  .game-header {
    text-align: center;
    padding: 20px;
    background-color: rgba(0, 0, 0, 0.5);
    border-bottom: 2px solid #ffd700;
  }

  .game-header h1 {
    margin: 0;
    font-size: 2em;
    color: #ffd700;
  }

  .game-content {
    display: flex;
    flex: 1;
    gap: 20px;
    padding: 20px;
  }

  .left-panel,
  .right-panel {
    width: 200px;
    display: flex;
    flex-direction: column;
    gap: 20px;
  }

  .main-area {
    flex: 1;
    display: flex;
    flex-direction: column;
    justify-content: center;
    align-items: center;
    gap: 20px;
    position: relative;
  }

  .info {
    background-color: rgba(255, 215, 0, 0.1);
    padding: 15px;
    border-radius: 8px;
    border: 1px solid #ffd700;
  }

  .info p {
    margin: 8px 0;
    font-size: 0.9em;
  }
</style>
