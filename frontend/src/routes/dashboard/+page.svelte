<script lang="ts">
  import { onMount } from 'svelte';
  import { fetchJSON } from '$lib/api.ts';

  import AssetList from '$lib/components/AssetList.svelte';
  import AssetDetail from '$lib/components/AssetDetail.svelte';
  import ScoreTable from '$lib/components/ScoreTable.svelte';
  import NetworkGraph from '$lib/components/NetworkGraph.svelte';

  import { selectedAsset } from '$lib/stores/SelectedAsset';
  import type { Asset } from '$lib/stores/SelectedAsset';
  import { writable } from 'svelte/store';

  interface Node {
    id: string;
  }

  interface Edge {
    source: string;
    target: string;
  }

  interface Topology {
    nodes: Node[];
    edges: Edge[];
  }

  let assets: Asset[] = [];
  let scores: any[] = [];
  let topology: Topology = { nodes: [], edges: [] };

  let loading = true;
  let loadError: string | null = null;

  // Subscribe to selected asset store
  let currentAsset: Asset | null = null;
  selectedAsset.subscribe(value => currentAsset = value);

  async function load() {
    loading = true;
    loadError = null;

    try {
      const [assetsData, scoresData, topoData] = await Promise.all([
        fetchJSON('/assets'),
        fetchJSON('/scores'),
        fetchJSON('/topology')
      ]);

      assets = Array.isArray(assetsData) ? assetsData : [];
      scores = Array.isArray(scoresData) ? scoresData : [];

      topology = {
        nodes: Array.isArray(topoData?.nodes) ? topoData.nodes : [],
        edges: Array.isArray(topoData?.edges) ? topoData.edges : []
      };
    } catch (err: any) {
      loadError = err?.message || 'Failed to load dashboard data';
      console.error('Dashboard fetch error', err);
    } finally {
      loading = false;
    }
  }

  onMount(load);
</script>

<style>
  section {
    margin-bottom: 2rem;
  }

  .loading,
  .error,
  .empty {
    padding: 1rem;
    font-size: 1.2rem;
    text-align: center;
  }

  .error {
    color: #b00020;
    font-weight: bold;
  }

  .empty {
    color: #555;
    font-style: italic;
  }

  .dashboard {
    display: grid;
    grid-template-columns: 1fr 2fr;
    gap: 1.5rem;
  }

  .assets-section {
    display: flex;
    flex-direction: column;
    gap: 1rem;
  }
</style>

{#if loading}
  <div class="loading">Loading dashboard data...</div>

{:else if loadError}
  <div class="error">{loadError}</div>

{:else}
  <div class="dashboard">
    <div class="assets-section">
      {#if assets.length > 0}
        <AssetList {assets} />
      {:else}
        <div class="empty">No assets available.</div>
      {/if}

      {#if scores.length > 0}
        <ScoreTable {scores} />
      {:else}
        <div class="empty">No risk scores available.</div>
      {/if}
    </div>

    <div class="asset-detail-section">
      <AssetDetail asset={currentAsset} />
    </div>
  </div>

  {#if topology.nodes.length > 0 || topology.edges.length > 0}
    <section>
      <NetworkGraph {topology} />
    </section>
  {:else}
    <div class="empty">No topology data available.</div>
  {/if}
{/if}
