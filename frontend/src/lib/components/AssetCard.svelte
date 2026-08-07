<script lang="ts">
  import type { Asset } from '$lib/stores/SelectedAsset';
  import { selectedAsset } from '$lib/stores/SelectedAsset';

  export let asset: Asset;

  const getScoreClass = (score?: number) => {
    if (score === undefined) return '';
    return score < 40 ? 'low' : score < 70 ? 'medium' : 'high';
  };

  // Update selected asset in store when card is clicked
  const handleClick = () => {
    selectedAsset.set(asset);
  };
</script>

<style>
  .card {
    border: 1px solid #e5e7eb;
    padding: 1rem;
    border-radius: 6px;
    background: #fff;
    cursor: pointer;
    display: flex;
    flex-direction: column;
    gap: 0.25rem;
    transition: border-color 0.15s ease;
  }

  .card:hover {
    border-color: #2563eb;
  }

  .name { font-size: 1.1rem; font-weight: 600; }
  .meta { font-size: 0.85rem; color: #555; }

  .score {
    margin-top: 0.25rem;
    padding: 0.25rem 0.5rem;
    width: fit-content;
    border-radius: 4px;
    font-size: 0.8rem;
    font-weight: 600;
  }

  .score.low { background: #d1fae5; color: #065f46; }
  .score.medium { background: #fef3c7; color: #92400e; }
  .score.high { background: #fee2e2; color: #991b1b; }
</style>

<div class="card" on:click={handleClick}>
  <div class="name">{asset.name}</div>
  <div class="meta">IP: {asset.ip}</div>
  <div class="meta">OS: {asset.os ?? 'Unknown'}</div>
  <div class="meta">Owner: {asset.owner ?? 'Unknown'}</div>
  <div class="meta">Criticality: {asset.criticality ?? 'Unclassified'}</div>
  {#if asset.score !== undefined}
    <div class="score {getScoreClass(asset.score)}">Score: {asset.score}</div>
  {/if}
</div>
