<script lang="ts">
  export let bet: number;
  export let maxBet: number;
  export let onChange: (newBet: number) => void;

  const handleIncrease = () => {
    onChange(Math.min(bet + 1, maxBet));
  };

  const handleDecrease = () => {
    onChange(Math.max(bet - 1, 0.1));
  };

  const handleMaxBet = () => {
    onChange(maxBet);
  };
</script>

<div class="bet-control">
  <div class="label">Bet Amount</div>
  <div class="controls">
    <button on:click={handleDecrease} class="btn-control">−</button>
    <input type="number" value={bet.toFixed(2)} readonly class="bet-display" />
    <button on:click={handleIncrease} class="btn-control">+</button>
  </div>
  <button on:click={handleMaxBet} class="btn-max">Max Bet</button>
</div>

<style>
  .bet-control {
    background-color: rgba(255, 215, 0, 0.1);
    border: 2px solid #ffd700;
    border-radius: 8px;
    padding: 15px;
  }

  .label {
    font-size: 0.9em;
    color: #ffd700;
    margin-bottom: 10px;
    font-weight: bold;
    text-align: center;
  }

  .controls {
    display: flex;
    gap: 8px;
    margin-bottom: 10px;
  }

  .btn-control {
    flex: 1;
    padding: 8px;
    background-color: #ffd700;
    color: #000;
    border: none;
    border-radius: 4px;
    font-weight: bold;
    cursor: pointer;
    font-size: 1.2em;
  }

  .btn-control:hover {
    background-color: #ffed4e;
  }

  .btn-control:active {
    transform: scale(0.95);
  }

  .bet-display {
    flex: 2;
    padding: 8px;
    text-align: center;
    background-color: rgba(0, 0, 0, 0.3);
    color: #ffd700;
    border: 1px solid #ffd700;
    border-radius: 4px;
    font-weight: bold;
  }

  .btn-max {
    width: 100%;
    padding: 8px;
    background-color: #ff4500;
    color: #fff;
    border: none;
    border-radius: 4px;
    cursor: pointer;
    font-weight: bold;
  }

  .btn-max:hover {
    background-color: #ff6b35;
  }

  .btn-max:active {
    transform: scale(0.95);
  }
</style>
