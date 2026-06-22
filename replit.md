# Gold (XAU/USD) Forex Analyzer

## Overview

This is a full-stack technical analysis dashboard for Gold (XAU/USD). It shows the current trend direction (bullish/bearish/neutral), price action with support & resistance levels, key indicators (RSI, MACD, moving averages, volume when available), and a resulting trading bias (up/down) with a plain-English explanation of every signal that contributed to it. All analysis is generated automatically from technical indicators for educational purposes only — it is **not financial advice**.

## User Preferences

Preferred communication style: Simple, everyday language.

## System Architecture

### Frontend Architecture
- **Framework**: React 18 with TypeScript
- **Build Tool**: Vite
- **Routing**: Wouter
- **State Management**: TanStack Query (polls the analysis/candles endpoints every 60s)
- **UI Components**: Radix UI primitives with shadcn/ui
- **Charts**: Recharts — custom candlestick rendering (via a `Bar` with a custom shape), RSI/MACD/volume panels, support & resistance reference lines
- **Styling**: Tailwind CSS, dark theme by default

### Backend Architecture
- **Runtime**: Node.js with Express.js, TypeScript throughout
- **Market data**: `server/services/marketData.ts` — pulls live XAU/USD candles from [Twelve Data](https://twelvedata.com) when `TWELVE_DATA_API_KEY` is set, with a 5-minute in-memory cache. Falls back to a realistic simulated random-walk dataset when no key is configured or the live request fails, so the app always works out of the box. The active `dataSource` ("live" | "simulated") is surfaced in every API response and shown as a badge in the UI.
- **Indicators**: `server/services/indicators.ts` — SMA(20/50/200), EMA(12/26), RSI(14), MACD(12,26,9), implemented as pure functions over the close-price series.
- **Support & resistance**: `server/services/supportResistance.ts` — swing high/low (fractal) detection with clustering, plus classic floor pivot points (P/R1/R2/S1/S2).
- **Signal engine**: `server/services/signalEngine.ts` — a transparent, rule-based scoring system that combines moving-average structure, MACD, RSI, and proximity to support/resistance into a trend (bullish/bearish/neutral), a trading bias (up/down), a confidence percentage, and a list of human-readable explanations for each contributing signal.

### API Endpoints
- `GET /api/gold/quote?interval=1day|1h` — current price, change, % change
- `GET /api/gold/candles?interval=1day|1h` — OHLCV candles merged with per-bar indicator values (for charting)
- `GET /api/gold/analysis?interval=1day|1h` — full analysis: trend, bias, confidence, indicator snapshot, support/resistance levels, signal explanations, and the risk disclaimer

### Data Layer
No database is used — everything is computed on the fly from the fetched/simulated candle series. There is no persistence requirement for this MVP.

## External Dependencies

### Market Data
- **Twelve Data** (optional): free-tier XAU/USD time series API. Configure via `TWELVE_DATA_API_KEY` in `.env` (see `.env.example`). Without a key, the app uses simulated data automatically.

### UI & Styling
- Radix UI, Tailwind CSS, Recharts, Lucide React icons

### Build & Development
- Vite, ESBuild, TSX, PostCSS
