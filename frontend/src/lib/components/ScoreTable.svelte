<script lang="ts">
  export type BreakdownItem = {
    plugin: string;
    score: number;
    reason: string;
  };

  export type Score = {
    ip: string;
    total_score: number;
    breakdown: BreakdownItem[];
  };

  export let scores: Score[] = [];
</script>

<style>
  table {
    width: 100%;
    border-collapse: collapse;
  }

  th,
  td {
    padding: 0.5rem;
    border-bottom: 1px solid #ddd;
    text-align: left;
  }

  .breakdown {
    margin-bottom: 0.25rem;
  }

  h2 {
    margin-bottom: 1rem;
  }

  .empty {
    font-style: italic;
    color: #555;
  }
</style>

<h2>Risk Scores</h2>

{#if scores.length > 0}
  <table>
    <thead>
      <tr>
        <th>IP</th>
        <th>Total Score</th>
        <th>Breakdown</th>
      </tr>
    </thead>
    <tbody>
      {#each scores as score (score.ip)}
        <tr>
          <td>{score.ip || 'Unknown'}</td>
          <td>{score.total_score ?? 0}</td>
          <td>
            {#if score.breakdown && score.breakdown.length > 0}
              {#each score.breakdown as item (item.plugin)}
                <div class="breakdown">
                  {item.plugin}: {item.score ?? 0} ({item.reason || 'No reason provided'})
                </div>
              {/each}
            {:else}
              <div class="breakdown">No breakdown available</div>
            {/if}
          </td>
        </tr>
      {/each}
    </tbody>
  </table>
{:else}
  <p class="empty">No risk scores available.</p>
{/if}
