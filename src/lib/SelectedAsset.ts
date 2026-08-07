import { writable } from 'svelte/store';

export interface Asset {
  id: string;
  name: string;
  ip: string;
  os?: string;
  owner?: string;
  criticality?: string;
  score?: number;
}

export const selectedAsset = writable<Asset | null>(null);
