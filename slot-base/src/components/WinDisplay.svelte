<script lang="ts">
  import { onMount } from 'svelte';

  export let amount: number;
  export let onComplete: () => void;

  let showWin = false;

  onMount(() => {
    showWin = true;
    const timer = setTimeout(() => {
      onComplete();
    }, 3000);

    return () => clearTimeout(timer);
  });
</script>

{#if showWin}
  <div class="win-display" class:animate={showWin}>
    <div class="win-amount">
      <span class="label">TOTAL WIN</span>
      <span class="value">${amount.toFixed(2)}</span>
    </div>
  </div>
{/if}

<style>
  .win-display {
    position: fixed;
    top: 50%;
    left: 50%;
    transform: translate(-50%, -50%);
    z-index: 1000;
  }

  .win-display.animate {
    animation: popIn 0.5s ease-out forwards;
  }

  .win-amount {
    background: linear-gradient(135deg, #ffd700, #ff4500);
    padding: 30px 50px;
    border-radius: 15px;
    text-align: center;
    box-shadow: 0 0 30px rgba(255, 215, 0, 0.8);
    border: 3px solid #fff;
  }

  .label {
    display: block;
    font-size: 0.9em;
    color: #000;
    font-weight: bold;
    margin-bottom: 10px;
    text-shadow: 0 0 5px rgba(0, 0, 0, 0.3);
  }

  .value {
    display: block;
    font-size: 2.5em;
    font-weight: bold;
    color: #000;
    text-shadow: 0 0 5px rgba(0, 0, 0, 0.3);
  }

  @keyframes popIn {
    0% {
      transform: translate(-50%, -50%) scale(0);
      opacity: 0;
    }
    50% {
      transform: translate(-50%, -50%) scale(1.1);
    }
    100% {
      transform: translate(-50%, -50%) scale(1);
      opacity: 1;
    }
  }
</style>
