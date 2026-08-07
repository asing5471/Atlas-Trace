<script lang="ts">
  import type { Asset } from '$lib/stores/SelectedAsset';
  import AssetCard from '$lib/components/AssetCard.svelte';

  export let assets: Asset[] = [];
</script>

<style>
  .assets-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
    gap: 1rem;
  }

  h2 {
    margin-bottom: 1rem;
  }

  .empty {
    font-style: italic;
    color: #555;
  }
</style>

<h2>Assets</h2>

{#if assets.length > 0}
  <div class="assets-grid">
    {#each assets as asset (asset.id)}
      <AssetCard {asset} />
    {/each}
  </div>
{:else}
  <p class="empty">No assets detected.</p>
{/if}
