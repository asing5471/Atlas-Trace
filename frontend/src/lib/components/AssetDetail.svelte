<script lang="ts">
  import { selectedAsset, type Asset } from '$lib/stores/SelectedAsset';
  import { derived } from 'svelte/store';

  // Subscribe to the currently selected asset
  const asset = selectedAsset;

  const safe = <T>(value: T | undefined, fallback: T) => value ?? fallback;
</script>

{#if $asset}
  <section class="asset-detail">
    <header class="asset-header">
      <h2>{safe($asset.name, 'Unnamed Asset')}</h2>
      <p class="asset-description">{safe($asset.description, 'No description available.')}</p>
    </header>

    <div class="asset-summary">
      <div class="summary-item">
        <span class="label">Risk Score</span>
        <span class="value">{safe($asset.score, 'N/A')}</span>
      </div>
      <div class="summary-item">
        <span class="label">Category</span>
        <span class="value">{safe($asset.category, 'Unknown')}</span>
      </div>
      <div class="summary-item">
        <span class="label">Criticality</span>
        <span class="value">{safe($asset.criticality, 'Unknown')}</span>
      </div>
    </div>

    <section class="asset-section">
      <h3>Dependencies</h3>
      {#if $asset.dependencies?.length}
        <ul class="list">{#each $asset.dependencies as dep}<li>{dep}</li>{/each}</ul>
      {:else}
        <p class="empty">No dependencies listed.</p>
      {/if}
    </section>

    <section class="asset-section">
      <h3>Connected Nodes</h3>
      {#if $asset.connected?.length}
        <ul class="list">{#each $asset.connected as node}<li>{node}</li>{/each}</ul>
      {:else}
        <p class="empty">No connected nodes.</p>
      {/if}
    </section>
  </section>
{:else}
  <p class="placeholder">Select an asset to view details.</p>
{/if}

<style>
  .asset-detail { display: flex; flex-direction: column; gap: 1.25rem; padding: 1rem; border: 1px solid #e3e3e3; border-radius: 6px; background: #fafafa; }
  .asset-header h2 { margin: 0; font-size: 1.4rem; font-weight: 600; }
  .asset-description { margin: 0.25rem 0 0; font-size: 0.95rem; color: #555; }
  .asset-summary { display: grid; grid-template-columns: repeat(auto-fit, minmax(140px, 1fr)); gap: 0.75rem; }
  .summary-item { padding: 0.75rem; border-radius: 4px; background: #fff; border: 1px solid #dedede; }
  .label { display: block; font-size: 0.8rem; color: #666; }
  .value { font-weight: 600; margin-top: 0.15rem; font-size: 1rem; }
  .asset-section h3 { margin: 0 0 0.5rem; font-size: 1.1rem; }
  .list { margin: 0; padding-left: 1.1rem; }
  .list li { margin: 0.15rem 0; }
  .empty { font-size: 0.9rem; color: #777; }
  .placeholder { padding: 0.5rem; color: #666; }
</style>
