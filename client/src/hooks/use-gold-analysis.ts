import { useQuery } from "@tanstack/react-query";
import type { AnalysisResult, CandleInterval, CandlesResponse } from "@shared/types";

const REFRESH_MS = 60_000;

export function useGoldAnalysis(interval: CandleInterval) {
  return useQuery<AnalysisResult>({
    queryKey: ["gold-analysis", interval],
    queryFn: async () => {
      const res = await fetch(`/api/gold/analysis?interval=${interval}`);
      if (!res.ok) throw new Error("Failed to load analysis");
      return res.json();
    },
    refetchInterval: REFRESH_MS,
  });
}

export function useGoldCandles(interval: CandleInterval) {
  return useQuery<CandlesResponse>({
    queryKey: ["gold-candles", interval],
    queryFn: async () => {
      const res = await fetch(`/api/gold/candles?interval=${interval}`);
      if (!res.ok) throw new Error("Failed to load candles");
      return res.json();
    },
    refetchInterval: REFRESH_MS,
  });
}
