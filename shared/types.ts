export type CandleInterval = "1day" | "1h";

export type DataSource = "live" | "simulated";

export interface Candle {
  time: string;
  open: number;
  high: number;
  low: number;
  close: number;
  volume?: number;
}

export interface ChartPoint extends Candle {
  sma20: number | null;
  sma50: number | null;
  sma200: number | null;
  rsi14: number | null;
  macd: number | null;
  macdSignal: number | null;
  macdHistogram: number | null;
}

export interface IndicatorSnapshot {
  sma20: number | null;
  sma50: number | null;
  sma200: number | null;
  ema12: number | null;
  ema26: number | null;
  rsi14: number | null;
  macd: number | null;
  macdSignal: number | null;
  macdHistogram: number | null;
}

export type LevelType = "support" | "resistance";

export interface SupportResistanceLevel {
  price: number;
  type: LevelType;
  strength: number;
  source: "swing" | "pivot";
  label: string;
}

export type SignalDirection = "bullish" | "bearish" | "neutral";

export interface SignalExplanation {
  indicator: string;
  direction: SignalDirection;
  detail: string;
  weight: number;
}

export type Trend = "bullish" | "bearish" | "neutral";
export type Bias = "up" | "down";

export interface AnalysisResult {
  symbol: string;
  interval: CandleInterval;
  asOf: string;
  price: number;
  previousClose: number;
  change: number;
  changePercent: number;
  dataSource: DataSource;
  trend: Trend;
  bias: Bias;
  confidence: number;
  score: number;
  indicators: IndicatorSnapshot;
  supportResistance: SupportResistanceLevel[];
  signals: SignalExplanation[];
  disclaimer: string;
}

export interface CandlesResponse {
  symbol: string;
  interval: CandleInterval;
  dataSource: DataSource;
  candles: ChartPoint[];
}

export interface QuoteResult {
  symbol: string;
  price: number;
  previousClose: number;
  change: number;
  changePercent: number;
  dataSource: DataSource;
  asOf: string;
}
