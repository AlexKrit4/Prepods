<script lang="ts">
  export let balance: number;
</script>

<div class="balance-display">
  <div class="label">Balance</div>
  <div class="amount">${balance.toFixed(2)}</div>
</div>

<style>
  .balance-display {
    background-color: rgba(255, 215, 0, 0.1);
    border: 2px solid #ffd700;
    border-radius: 8px;
    padding: 15px;
    text-align: center;
  }

  .label {
    font-size: 0.9em;
    color: #ffd700;
    margin-bottom: 8px;
    font-weight: bold;
  }

  .amount {
    font-size: 1.8em;
    font-weight: bold;
    color: #ffd700;
  }
</style>
