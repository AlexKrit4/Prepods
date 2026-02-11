<script lang="ts">
  import { getSymbolColor } from '../game/symbols';

  export let name: string;
</script>

<div class="symbol" style="background-color: {getSymbolColor(name)}">
  <span>{name}</span>
</div>

<style>
  .symbol {
    width: 100%;
    height: 100%;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 4px;
    font-weight: bold;
    font-size: 1.2em;
    color: #000;
    box-shadow: 0 0 10px rgba(255, 215, 0, 0.3);
    transition: transform 0.2s;
  }

  .symbol:hover {
    transform: scale(1.05);
  }
</style>
