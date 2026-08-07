import { writable } from 'svelte/store';
import type { Asset } from './DashboardStore';

// Store to hold the currently selected asset
export const selectedAsset = writable<Asset | null>(null);
