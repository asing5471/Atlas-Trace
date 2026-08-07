<script lang="ts">
  import { onMount, tick } from 'svelte';

  export type Node = {
    id: string;
    classification?: string;
  };

  export type Edge = { source: string; target: string };

  export let topology: { nodes: Node[]; edges: Edge[] } = { nodes: [], edges: [] };

  let canvas: HTMLCanvasElement;
  let ctx: CanvasRenderingContext2D | null = null;
  let width = 800;
  let height = 500;

  type SimNode = { id: string; x: number; y: number; classification?: string };
  type SimEdge = { source: SimNode; target: SimNode };

  let simNodes: SimNode[] = [];
  let simEdges: SimEdge[] = [];
  let animationFrame: number;

  // Map classification to consistent colors
  function nodeColor(classification: string | undefined) {
    switch (classification) {
      case 'Critical':
        return '#b30000';
      case 'High':
        return '#cc6600';
      case 'Medium':
        return '#c2a300';
      case 'Low':
        return '#2d7d46';
      default:
        return '#444';
    }
  }

  function stepSimulation() {
    for (let i = 0; i < simNodes.length; i++) {
      for (let j = i + 1; j < simNodes.length; j++) {
        const dx = simNodes[j].x - simNodes[i].x;
        const dy = simNodes[j].y - simNodes[i].y;
        const dist = Math.sqrt(dx * dx + dy * dy) || 1;
        const force = 120 / (dist * dist);

        simNodes[i].x -= (dx / dist) * force;
        simNodes[i].y -= (dy / dist) * force;
        simNodes[j].x += (dx / dist) * force;
        simNodes[j].y += (dy / dist) * force;
      }
    }

    for (const e of simEdges) {
      const { source: a, target: b } = e;
      const dx = b.x - a.x;
      const dy = b.y - a.y;
      const dist = Math.sqrt(dx * dx + dy * dy) || 1;
      const targetDist = 120;
      const diff = dist - targetDist;
      const force = diff * 0.02;

      a.x += (dx / dist) * force;
      a.y += (dy / dist) * force;
      b.x -= (dx / dist) * force;
      b.y -= (dy / dist) * force;
    }
  }

  function draw() {
    if (!ctx) return;

    ctx.clearRect(0, 0, width, height);

    ctx.strokeStyle = '#999';
    ctx.lineWidth = 1;
    for (const e of simEdges) {
      ctx.beginPath();
      ctx.moveTo(e.source.x, e.source.y);
      ctx.lineTo(e.target.x, e.target.y);
      ctx.stroke();
    }

    for (const n of simNodes) {
      ctx.fillStyle = nodeColor(n.classification);
      ctx.beginPath();
      ctx.arc(n.x, n.y, 6, 0, Math.PI * 2);
      ctx.fill();
    }
  }

  function frame() {
    stepSimulation();
    draw();
    animationFrame = requestAnimationFrame(frame);
  }

  async function initialize() {
    if (!canvas) return;
    ctx = canvas.getContext('2d');
    if (!ctx) return;

    width = canvas.clientWidth;
    height = canvas.clientHeight;
    canvas.width = width;
    canvas.height = height;

    simNodes = topology.nodes.map(n => ({
      id: n.id,
      classification: n.classification,
      x: Math.random() * width,
      y: Math.random() * height
    }));

    const nodeMap = new Map(simNodes.map(n => [n.id, n]));
    simEdges = topology.edges
      .map(e => {
        const source = nodeMap.get(e.source);
        const target = nodeMap.get(e.target);
        if (!source || !target) return null;
        return { source, target };
      })
      .filter(Boolean) as SimEdge[];

    await tick();
    frame();
  }

  onMount(() => {
    initialize();
    const handleResize = () => {
      if (!canvas) return;
      width = canvas.clientWidth;
      height = canvas.clientHeight;
      canvas.width = width;
      canvas.height = height;
    };
    window.addEventListener('resize', handleResize);

    return () => {
      cancelAnimationFrame(animationFrame);
      window.removeEventListener('resize', handleResize);
    };
  });
</script>

<style>
  canvas {
    width: 100%;
    height: 500px;
    border: 1px solid #ddd;
    border-radius: 4px;
  }
</style>

{#if topology.nodes.length === 0}
  <div>No topology data available.</div>
{:else}
  <canvas bind:this={canvas}></canvas>
{/if}
