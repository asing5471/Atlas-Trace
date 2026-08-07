<script lang="ts">
  import NavBar from '$lib/components/NavBar.svelte';
</script>

<style>
  main {
    padding: 2rem;
    max-width: 1200px;
    margin: auto;
    min-height: calc(100vh - 64px); /* ensure full viewport minus nav */
    background-color: #f3f4f6;
  }

  :global(body) {
    margin: 0;
    font-family: system-ui, sans-serif;
    background-color: #f3f4f6;
  }
</style>

<NavBar />

<main>
  <slot />
</main>
