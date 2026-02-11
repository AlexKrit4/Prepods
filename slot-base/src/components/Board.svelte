<script lang="ts">
  import type { Board } from '../types/index';
  import Symbol from './Symbol.svelte';

  export let board: Board;
  export let isSpinning = false;

  // Board dimensions (5 reels, 3 rows)
  const reels = 5;
  const rows = 3;
</script>

<div class="board" class:spinning={isSpinning}>
  {#each Array(reels) as _, reelIndex}
    <div class="reel">
      {#each Array(rows) as _, rowIndex}
        <div class="cell">
          {#if board[reelIndex]?.[rowIndex]}
            <Symbol name={board[reelIndex][rowIndex].name} />
          {/if}
        </div>
      {/each}
    </div>
  {/each}
</div>

<style>
  .board {
    display: flex;
    gap: 10px;
    background-color: rgba(0, 0, 0, 0.3);
    padding: 20px;
    border-radius: 10px;
    border: 3px solid #ffd700;
    backdrop-filter: blur(5px);
  }

  .board.spinning {
    animation: shake 0.1s infinite;
  }

  .reel {
    display: flex;
    flex-direction: column;
    gap: 8px;
  }

  .cell {
    width: 80px;
    height: 80px;
    display: flex;
    align-items: center;
    justify-content: center;
    background-color: rgba(255, 215, 0, 0.05);
    border: 2px solid #ffd700;
    border-radius: 5px;
  }

  @keyframes shake {
    0%, 100% {
      transform: translateX(0);
    }
    25% {
      transform: translateX(-2px);
    }
    75% {
      transform: translateX(2px);
    }
  }
</style>
