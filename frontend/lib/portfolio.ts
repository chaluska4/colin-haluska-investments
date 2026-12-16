import { api, Portfolio } from "@/lib/api/client";

let creating: Promise<Portfolio> | null = null;

/** Creates "My Portfolio" once when an account has none, including across double-mounts. */
export async function ensureDefaultPortfolio(portfolios: Portfolio[]): Promise<Portfolio[]> {
  if (portfolios.length > 0) return portfolios;
  if (!creating) {
    creating = api.createPortfolio("My Portfolio").finally(() => {
      creating = null;
    });
  }
  return [await creating];
}
