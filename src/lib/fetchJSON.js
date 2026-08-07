// frontend/src/lib/api.ts
// Type-safe JSON fetch helper for the dashboard app

export interface FetchOptions extends RequestInit {
  body?: any;
}

/**
 * Fetch JSON data from the backend with consistent error handling.
 * All requests are routed to the Python dashboard backend.
 */
export async function fetchJSON(path: string, options: FetchOptions = {}): Promise<any> {
  const url = `http://localhost:8765${path}`;

  const fetchOptions: RequestInit = {
    method: options.method || 'GET',
    headers: {
      'Content-Type': 'application/json',
      ...(options.headers || {})
    }
  };

  // Only include body for non-GET requests
  if (options.body && fetchOptions.method !== 'GET') {
    fetchOptions.body = JSON.stringify(options.body);
  }

  try {
    const res = await fetch(url, fetchOptions);
    if (!res.ok) {
      const text = await res.text();
      throw new Error(`Request failed with status ${res.status}: ${text}`);
    }
    return await res.json();
  } catch (err) {
    console.error(`fetchJSON error for ${url}`, err);
    throw err;
  }
}
