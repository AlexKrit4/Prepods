<script lang="ts">
  import { createEventDispatcher } from 'svelte';

  export let isSpinning = false;
  export let disabled = false;

  const dispatch = createEventDispatcher();

  const handleSpin = () => {
    dispatch('spin');
  };
</script>

<button
  on:click={handleSpin}
  disabled={disabled || isSpinning}
  class="spin-button"
  class:spinning={isSpinning}
>
  {#if isSpinning}
    <span class="spinner"></span>
    Spinning...
  {:else}
    SPIN
  {/if}
</button>

<style>
  .spin-button {
    padding: 15px 40px;
    font-size: 1.5em;
    font-weight: bold;
    background-color: #ffd700;
    color: #000;
    border: 3px solid #ff4500;
    border-radius: 10px;
    cursor: pointer;
    transition: all 0.3s;
    display: flex;
    align-items: center;
    gap: 10px;
    justify-content: center;
  }

  .spin-button:hover:not(:disabled) {
    background-color: #ffed4e;
    transform: scale(1.05);
    box-shadow: 0 0 20px rgba(255, 215, 0, 0.5);
  }

  .spin-button:active:not(:disabled) {
    transform: scale(0.98);
  }

  .spin-button:disabled {
    background-color: #999;
    color: #666;
    cursor: not-allowed;
    opacity: 0.6;
  }

  .spin-button.spinning {
    background-color: #ff4500;
    color: #fff;
  }

  .spinner {
    display: inline-block;
    width: 20px;
    height: 20px;
    border: 3px solid rgba(255, 255, 255, 0.3);
    border-top: 3px solid #fff;
    border-radius: 50%;
    animation: spin 1s linear infinite;
  }

  @keyframes spin {
    0% {
      transform: rotate(0deg);
    }
    100% {
      transform: rotate(360deg);
    }
  }
</style>
