import type { Candle, CandleInterval, DataSource, QuoteResult } from "@shared/types";

const TWELVE_DATA_BASE = "https://api.twelvedata.com/time_series";
const SYMBOL = "XAU/USD";
const CACHE_TTL_MS = 5 * 60 * 1000;
const SIMULATED_BARS = 300;

interface CacheEntry {
  candles: Candle[];
  source: DataSource;
  fetchedAt: number;
}

const cache = new Map<CandleInterval, CacheEntry>();

function round2(n: number): number {
  return Math.round(n * 100) / 100;
}

export async function getMarketData(interval: CandleInterval): Promise<{ candles: Candle[]; source: DataSource }> {
  const cached = cache.get(interval);
  if (cached && Date.now() - cached.fetchedAt < CACHE_TTL_MS) {
    return { candles: cached.candles, source: cached.source };
  }

  const apiKey = process.env.TWELVE_DATA_API_KEY;
  if (apiKey) {
    try {
      const candles = await fetchTwelveData(interval, apiKey);
      cache.set(interval, { candles, source: "live", fetchedAt: Date.now() });
      return { candles, source: "live" };
    } catch (error) {
      console.error("[marketData] Twelve Data fetch failed, falling back to simulated data:", (error as Error).message);
    }
  }

  const candles = simulateCandles(interval);
  cache.set(interval, { candles, source: "simulated", fetchedAt: Date.now() });
  return { candles, source: "simulated" };
}

export async function getQuote(interval: CandleInterval): Promise<QuoteResult> {
  const { candles, source } = await getMarketData(interval);
  const current = candles[candles.length - 1];
  const previous = candles[candles.length - 2] ?? current;
  const change = current.close - previous.close;
  const changePercent = previous.close !== 0 ? (change / previous.close) * 100 : 0;

  return {
    symbol: SYMBOL,
    price: round2(current.close),
    previousClose: round2(previous.close),
    change: round2(change),
    changePercent: round2(changePercent),
    dataSource: source,
    asOf: current.time,
  };
}

async function fetchTwelveData(interval: CandleInterval, apiKey: string): Promise<Candle[]> {
  const tdInterval = interval === "1day" ? "1day" : "1h";
  const url = `${TWELVE_DATA_BASE}?symbol=${encodeURIComponent(SYMBOL)}&interval=${tdInterval}&outputsize=${SIMULATED_BARS}&apikey=${apiKey}`;
  const res = await fetch(url);
  if (!res.ok) throw new Error(`Twelve Data HTTP ${res.status}`);

  const data = (await res.json()) as { status?: string; message?: string; values?: any[] };
  if (data.status === "error" || !Array.isArray(data.values)) {
    throw new Error(data.message || "Twelve Data returned no usable data");
  }

  return data.values
    .map((v) => ({
      time: v.datetime,
      open: parseFloat(v.open),
      high: parseFloat(v.high),
      low: parseFloat(v.low),
      close: parseFloat(v.close),
      volume: v.volume !== undefined && v.volume !== null ? parseFloat(v.volume) : undefined,
    }))
    .reverse();
}

function simulateCandles(interval: CandleInterval): Candle[] {
  const isDaily = interval === "1day";
  const basePrice = 2650;
  const volatility = isDaily ? 0.009 : 0.0035;
  const driftBias = (Math.random() - 0.5) * 0.0006;

  const now = new Date();
  const candles: Candle[] = [];
  let price = basePrice * (0.97 + Math.random() * 0.06);

  for (let i = SIMULATED_BARS; i >= 0; i--) {
    const time = new Date(now);
    if (isDaily) time.setUTCDate(time.getUTCDate() - i);
    else time.setUTCHours(time.getUTCHours() - i);

    const change = (driftBias + (Math.random() - 0.5) * volatility) * price;
    const open = price;
    const close = price + change;
    const high = Math.max(open, close) + Math.random() * volatility * price * 0.5;
    const low = Math.min(open, close) - Math.random() * volatility * price * 0.5;

    candles.push({
      time: time.toISOString(),
      open: round2(open),
      high: round2(high),
      low: round2(low),
      close: round2(close),
    });

    price = close;
  }

  return candles;
}
