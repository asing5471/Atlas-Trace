<script>
  import { fetchJSON } from '../api.js';
  let assets = [];

  fetchJSON('/assets').then(data => assets = data);
</script>

<h2>Assets</h2>

<ul>
  {#each assets as a}
    <li>{a.ip} {a.type}</li>
  {/each}
</ul>
