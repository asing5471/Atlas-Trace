<script lang="ts">
  import { page } from '$app/stores';
  import { derived } from 'svelte/store';

  const currentPath = derived(page, ($page) => $page.url.pathname);

  // Full navigation for all dashboard sections
  const links = [
    { href: '/dashboard', label: 'Dashboard' },
    { href: '/assets', label: 'Assets' },
    { href: '/scores', label: 'Risk Scores' },
    { href: '/topology', label: 'Topology' }
  ];
</script>

<style>
  nav {
    display: flex;
    gap: 2rem;
    padding: 1rem 2rem;
    background-color: #1f2937;
    color: #f9fafb;
    font-weight: bold;
    align-items: center;
  }

  a {
    text-decoration: none;
    color: inherit;
    padding: 0.25rem 0.5rem;
    border-radius: 4px;
    transition: background-color 0.15s ease;
  }

  a.active {
    background-color: #3b82f6;
    color: white;
  }

  a:hover {
    background-color: #2563eb;
    color: white;
  }
</style>

<nav>
  {#each links as link (link.href)}
    <a
      href={link.href}
      class:active={$currentPath === link.href}
    >
      {link.label}
    </a>
  {/each}
</nav>
