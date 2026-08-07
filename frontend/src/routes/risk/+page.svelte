<script>
  import { fetchJSON } from '../api.js';
  let scores = [];

  fetchJSON('/scores').then(data => scores = data);
</script>

<h2>Risk Scores</h2>

<ul>
  {#each scores as s}
    <li>{s.asset}: {s.score}</li>
  {/each}
</ul>
