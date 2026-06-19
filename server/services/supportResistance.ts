import type { Candle, SupportResistanceLevel } from "@shared/types";

const CLUSTER_THRESHOLD_PCT = 0.004;

function round2(n: number): number {
  return Math.round(n * 100) / 100;
}

function findSwingPoints(candles: Candle[], lookback: number) {
  const highs: number[] = [];
  const lows: number[] = [];

  for (let i = lookback; i < candles.length - lookback; i++) {
    const window = candles.slice(i - lookback, i + lookback + 1);
    const candle = candles[i];
    if (window.every((c) => c.high <= candle.high)) highs.push(candle.high);
    if (window.every((c) => c.low >= candle.low)) lows.push(candle.low);
  }
  return { highs, lows };
}

function clusterLevels(prices: number[]): { price: number; touches: number }[] {
  if (prices.length === 0) return [];
  const sorted = [...prices].sort((a, b) => a - b);
  const clusters: { sum: number; count: number }[] = [];

  for (const price of sorted) {
    const current = clusters[clusters.length - 1];
    if (current && Math.abs(price - current.sum / current.count) / price <= CLUSTER_THRESHOLD_PCT) {
      current.sum += price;
      current.count += 1;
    } else {
      clusters.push({ sum: price, count: 1 });
    }
  }
  return clusters.map((c) => ({ price: c.sum / c.count, touches: c.count }));
}

function classicPivotPoints(lastCandle: Candle) {
  const { high, low, close } = lastCandle;
  const pivot = (high + low + close) / 3;
  return {
    pivot,
    r1: 2 * pivot - low,
    r2: pivot + (high - low),
    s1: 2 * pivot - high,
    s2: pivot - (high - low),
  };
}

export function getSupportResistance(candles: Candle[], lookbackWindow = 90): SupportResistanceLevel[] {
  if (candles.length < 10) return [];

  const recent = candles.slice(-lookbackWindow);
  const currentPrice = candles[candles.length - 1].close;
  const { highs, lows } = findSwingPoints(recent, 3);

  const resistanceClusters = clusterLevels(highs.filter((h) => h > currentPrice));
  const supportClusters = clusterLevels(lows.filter((l) => l < currentPrice));

  const levels: SupportResistanceLevel[] = [];

  resistanceClusters
    .sort((a, b) => a.price - b.price)
    .slice(0, 4)
    .forEach((c) =>
      levels.push({
        price: round2(c.price),
        type: "resistance",
        strength: c.touches,
        source: "swing",
        label: `Swing resistance (${c.touches} touch${c.touches > 1 ? "es" : ""})`,
      }),
    );

  supportClusters
    .sort((a, b) => b.price - a.price)
    .slice(0, 4)
    .forEach((c) =>
      levels.push({
        price: round2(c.price),
        type: "support",
        strength: c.touches,
        source: "swing",
        label: `Swing support (${c.touches} touch${c.touches > 1 ? "es" : ""})`,
      }),
    );

  const pivots = classicPivotPoints(candles[candles.length - 1]);
  levels.push(
    {
      price: round2(pivots.pivot),
      type: pivots.pivot >= currentPrice ? "resistance" : "support",
      strength: 1,
      source: "pivot",
      label: "Pivot point (P)",
    },
    { price: round2(pivots.r1), type: "resistance", strength: 1, source: "pivot", label: "Pivot R1" },
    { price: round2(pivots.r2), type: "resistance", strength: 1, source: "pivot", label: "Pivot R2" },
    { price: round2(pivots.s1), type: "support", strength: 1, source: "pivot", label: "Pivot S1" },
    { price: round2(pivots.s2), type: "support", strength: 1, source: "pivot", label: "Pivot S2" },
  );

  return levels.sort((a, b) => b.price - a.price);
}
