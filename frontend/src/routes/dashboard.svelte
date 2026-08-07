<script lang="ts">
  import { onMount } from 'svelte';
  import { dashboard } from '$lib/stores/DashboardStore';
  import { selectedAsset } from '$lib/stores/SelectedAsset';
  import AssetCard from '$lib/components/AssetCard.svelte';
  import AssetDetail from '$lib/components/AssetDetail.svelte';

  let assets = [];

  // Subscribe to dashboard store and extract assets
  const unsubscribe = dashboard.subscribe(($dashboard) => {
    assets = $dashboard.assets;
  });

  // Select asset handler
  function handleSelect(id: string) {
    const asset = assets.find(a => a.id === id);
    selectedAsset.set(asset ?? null);
  }

  onMount(() => {
    dashboard.refresh();
    return () => unsubscribe();
  });
</script>

<style>
  .dashboard {
    display: flex;
    gap: 1rem;
    padding: 1rem;
  }

  .asset-list {
    flex: 1;
    display: grid;
    gap: 0.5rem;
  }

  .asset-detail-container {
    flex: 2;
  }
</style>

<div class="dashboard">
  <div class="asset-list">
    {#each assets as asset (asset.id)}
      <AssetCard {asset} onSelect={handleSelect} />
    {/each}
    {#if assets.length === 0}
      <p>No assets detected.</p>
    {/if}
  </div>

  <div class="asset-detail-container">
    <AssetDetail />
  </div>
</div>
