import { writable } from 'svelte/store';

export interface Asset {
  ip: string;
  os?: string;
  open_ports?: number[];
  classification?: string;
}

export interface ScoreBreakdown {
  plugin: string;
  score: number;
  reason: string;
}

export interface Score {
  ip: string;
  total_score: number;
  breakdown: ScoreBreakdown[];
}

export interface TopologyNode {
  id: string;
  label?: string;
}

export interface TopologyEdge {
  from: string;
  to: string;
  label?: string;
}

export interface Topology {
  nodes: TopologyNode[];
  edges: TopologyEdge[];
}

export interface DashboardData {
  assets: Asset[];
  topology: Topology;
  scores: Score[];
}

function createDashboardStore() {
  const { subscribe, set } = writable<DashboardData>({
    assets: [],
    topology: { nodes: [], edges: [] },
    scores: [],
  });

  async function fetchJSON<T>(path: string): Promise<T> {
    try {
      const res = await fetch(path);
      if (!res.ok) throw new Error(`Failed to fetch ${path}: ${res.status}`);
      return await res.json();
    } catch (err) {
      console.error(err);
      return null as unknown as T;
    }
  }

  const refresh = async () => {
    try {
      const [assets, topology, scores] = await Promise.all([
        fetchJSON<Asset[]>('/assets'),
        fetchJSON<Topology>('/topology'),
        fetchJSON<Score[]>('/scores'),
      ]);

      set({
        assets: assets || [],
        topology: topology || { nodes: [], edges: [] },
        scores: scores || [],
      });
    } catch (err) {
      console.error('Failed to refresh dashboard data', err);
    }
  };

  return {
    subscribe,
    refresh,
  };
}

export const dashboard = createDashboardStore();
