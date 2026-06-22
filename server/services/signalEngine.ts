import type {
  AnalysisResult,
  Bias,
  Candle,
  CandleInterval,
  DataSource,
  IndicatorSnapshot,
  SignalDirection,
  SignalExplanation,
  SupportResistanceLevel,
  Trend,
} from "@shared/types";
import { computeIndicatorSeries, lastDefined, type IndicatorSeries } from "./indicators";
import { getSupportResistance } from "./supportResistance";

const MAX_SCORE = 10;

const DISCLAIMER =
  "This analysis is generated automatically from historical price data and technical indicators for educational and informational purposes only. It is not financial advice. Trading XAU/USD and other forex instruments carries a high level of risk and may result in the loss of your invested capital. Always do your own research and consult a licensed financial advisor before making trading decisions.";

function round2(n: number): number {
  return Math.round(n * 100) / 100;
}

function fmt(n: number): string {
  return n.toFixed(2);
}

function diffSeries(a: (number | null)[], b: (number | null)[]): (number | null)[] {
  return a.map((v, i) => (v !== null && b[i] !== null ? v - (b[i] as number) : null));
}

function wasRecentCrossover(series: (number | null)[], direction: "up" | "down", withinBars: number): boolean {
  const validIdxs: number[] = [];
  for (let i = series.length - 1; i >= 0 && validIdxs.length <= withinBars; i--) {
    if (series[i] !== null) validIdxs.push(i);
  }
  for (let k = 0; k < validIdxs.length - 1 && k < withinBars; k++) {
    const curr = series[validIdxs[k]] as number;
    const prev = series[validIdxs[k + 1]] as number;
    if (direction === "up" && prev <= 0 && curr > 0) return true;
    if (direction === "down" && prev >= 0 && curr < 0) return true;
  }
  return false;
}

interface ScoredSignals {
  score: number;
  signals: SignalExplanation[];
}

function scoreSignals(
  price: number,
  indicators: IndicatorSnapshot,
  series: IndicatorSeries,
  levels: SupportResistanceLevel[],
): ScoredSignals {
  const signals: SignalExplanation[] = [];
  let score = 0;

  const add = (indicator: string, direction: SignalDirection, detail: string, weight: number) => {
    signals.push({ indicator, direction, detail, weight });
    score += weight;
  };

  if (indicators.sma50 !== null && indicators.sma200 !== null) {
    if (price > indicators.sma50 && indicators.sma50 > indicators.sma200) {
      add(
        "Moving averages",
        "bullish",
        `Price ($${fmt(price)}) is above the SMA50 ($${fmt(indicators.sma50)}), which is above the SMA200 ($${fmt(indicators.sma200)}) — bullish trend structure.`,
        2,
      );
    } else if (price < indicators.sma50 && indicators.sma50 < indicators.sma200) {
      add(
        "Moving averages",
        "bearish",
        `Price ($${fmt(price)}) is below the SMA50 ($${fmt(indicators.sma50)}), which is below the SMA200 ($${fmt(indicators.sma200)}) — bearish trend structure.`,
        -2,
      );
    } else {
      add(
        "Moving averages",
        "neutral",
        `SMA50 ($${fmt(indicators.sma50)}) and SMA200 ($${fmt(indicators.sma200)}) are mixed relative to price — no clear long-term trend structure.`,
        0,
      );
    }
  }

  const maDiff = diffSeries(series.sma50, series.sma200);
  if (wasRecentCrossover(maDiff, "up", 5)) {
    add("Golden cross", "bullish", "SMA50 crossed above SMA200 in the last few bars — a classic long-term bullish signal.", 1);
  } else if (wasRecentCrossover(maDiff, "down", 5)) {
    add("Death cross", "bearish", "SMA50 crossed below SMA200 in the last few bars — a classic long-term bearish signal.", -1);
  }

  if (indicators.sma20 !== null) {
    if (price > indicators.sma20) {
      add("Short-term trend (SMA20)", "bullish", `Price is trading above the 20-period SMA ($${fmt(indicators.sma20)}) — short-term bullish momentum.`, 1);
    } else {
      add("Short-term trend (SMA20)", "bearish", `Price is trading below the 20-period SMA ($${fmt(indicators.sma20)}) — short-term bearish momentum.`, -1);
    }
  }

  if (indicators.macd !== null && indicators.macdSignal !== null && indicators.macdHistogram !== null) {
    if (indicators.macd > indicators.macdSignal && indicators.macdHistogram > 0) {
      add(
        "MACD",
        "bullish",
        `MACD line (${fmt(indicators.macd)}) is above the signal line (${fmt(indicators.macdSignal)}) with a positive histogram — bullish momentum.`,
        2,
      );
    } else if (indicators.macd < indicators.macdSignal && indicators.macdHistogram < 0) {
      add(
        "MACD",
        "bearish",
        `MACD line (${fmt(indicators.macd)}) is below the signal line (${fmt(indicators.macdSignal)}) with a negative histogram — bearish momentum.`,
        -2,
      );
    } else {
      add("MACD", "neutral", "MACD and signal lines are converging — momentum is indecisive.", 0);
    }

    const macdDiff = diffSeries(series.macd, series.macdSignal);
    if (wasRecentCrossover(macdDiff, "up", 3)) {
      add("MACD crossover", "bullish", "MACD line crossed above the signal line within the last few sessions — fresh bullish momentum signal.", 1);
    } else if (wasRecentCrossover(macdDiff, "down", 3)) {
      add("MACD crossover", "bearish", "MACD line crossed below the signal line within the last few sessions — fresh bearish momentum signal.", -1);
    }
  }

  if (indicators.rsi14 !== null) {
    const r = indicators.rsi14;
    if (r >= 70) {
      add("RSI (14)", "bearish", `RSI is ${fmt(r)} — overbought territory. Upside momentum may be stretched and a pullback is possible.`, -1);
    } else if (r >= 55) {
      add("RSI (14)", "bullish", `RSI is ${fmt(r)} — positive momentum, above the midline.`, 1);
    } else if (r > 45) {
      add("RSI (14)", "neutral", `RSI is ${fmt(r)} — near the midline, momentum is balanced.`, 0);
    } else if (r > 30) {
      add("RSI (14)", "bearish", `RSI is ${fmt(r)} — negative momentum, below the midline.`, -1);
    } else {
      add("RSI (14)", "bullish", `RSI is ${fmt(r)} — oversold territory. Downside momentum may be stretched and a bounce is possible.`, 1);
    }
  }

  const nearestResistance = levels
    .filter((l) => l.type === "resistance" && l.price >= price)
    .sort((a, b) => a.price - b.price)[0];
  const nearestSupport = levels
    .filter((l) => l.type === "support" && l.price <= price)
    .sort((a, b) => b.price - a.price)[0];

  if (nearestResistance) {
    const distancePct = ((nearestResistance.price - price) / price) * 100;
    if (distancePct <= 0.5) {
      add(
        "Resistance proximity",
        "bearish",
        `Price is within ${distancePct.toFixed(2)}% of resistance near $${fmt(nearestResistance.price)} (${nearestResistance.label}) — upside may stall here.`,
        -1,
      );
    }
  }

  if (nearestSupport) {
    const distancePct = ((price - nearestSupport.price) / price) * 100;
    if (distancePct <= 0.5) {
      add(
        "Support proximity",
        "bullish",
        `Price is within ${distancePct.toFixed(2)}% of support near $${fmt(nearestSupport.price)} (${nearestSupport.label}) — downside may find buyers here.`,
        1,
      );
    }
  }

  return { score, signals };
}

export function computeAnalysis(
  candles: Candle[],
  symbol: string,
  interval: CandleInterval,
  dataSource: DataSource,
): AnalysisResult {
  const series = computeIndicatorSeries(candles);

  const indicators: IndicatorSnapshot = {
    sma20: lastDefined(series.sma20),
    sma50: lastDefined(series.sma50),
    sma200: lastDefined(series.sma200),
    ema12: lastDefined(series.ema12),
    ema26: lastDefined(series.ema26),
    rsi14: lastDefined(series.rsi14),
    macd: lastDefined(series.macd),
    macdSignal: lastDefined(series.macdSignal),
    macdHistogram: lastDefined(series.macdHistogram),
  };

  const currentCandle = candles[candles.length - 1];
  const previousCandle = candles[candles.length - 2] ?? currentCandle;
  const price = currentCandle.close;
  const previousClose = previousCandle.close;
  const change = price - previousClose;
  const changePercent = previousClose !== 0 ? (change / previousClose) * 100 : 0;

  const supportResistance = getSupportResistance(candles);
  const { score, signals } = scoreSignals(price, indicators, series, supportResistance);

  const trend: Trend = score >= 3 ? "bullish" : score <= -3 ? "bearish" : "neutral";
  const bias: Bias = score >= 0 ? "up" : "down";
  const confidence = Math.min(100, Math.round((Math.abs(score) / MAX_SCORE) * 100));

  return {
    symbol,
    interval,
    asOf: currentCandle.time,
    price: round2(price),
    previousClose: round2(previousClose),
    change: round2(change),
    changePercent: round2(changePercent),
    dataSource,
    trend,
    bias,
    confidence,
    score,
    indicators: {
      sma20: indicators.sma20 !== null ? round2(indicators.sma20) : null,
      sma50: indicators.sma50 !== null ? round2(indicators.sma50) : null,
      sma200: indicators.sma200 !== null ? round2(indicators.sma200) : null,
      ema12: indicators.ema12 !== null ? round2(indicators.ema12) : null,
      ema26: indicators.ema26 !== null ? round2(indicators.ema26) : null,
      rsi14: indicators.rsi14 !== null ? round2(indicators.rsi14) : null,
      macd: indicators.macd !== null ? round2(indicators.macd) : null,
      macdSignal: indicators.macdSignal !== null ? round2(indicators.macdSignal) : null,
      macdHistogram: indicators.macdHistogram !== null ? round2(indicators.macdHistogram) : null,
    },
    supportResistance,
    signals,
    disclaimer: DISCLAIMER,
  };
}
