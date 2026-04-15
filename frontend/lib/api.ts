import { DashboardSnapshot, fallbackDashboard } from "./workbench";


export const API_BASE_URL =
  process.env.NEXT_PUBLIC_API_BASE_URL ?? "http://127.0.0.1:8000/api";


async function fetchJson<T>(path: string, fallback: T): Promise<T> {
  try {
    const response = await fetch(`${API_BASE_URL}${path}`, {
      cache: "no-store",
    });

    if (!response.ok) {
      throw new Error(`Request failed with ${response.status}`);
    }

    return (await response.json()) as T;
  } catch {
    return fallback;
  }
}


export async function getDashboardSnapshot(): Promise<DashboardSnapshot> {
  return fetchJson("/dashboard/", fallbackDashboard);
}

