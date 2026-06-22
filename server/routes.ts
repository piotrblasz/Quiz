import type { Express, Request } from "express";
import { createServer, type Server } from "http";
import type { CandleInterval } from "@shared/types";
import { getMarketData, getQuote } from "./services/marketData";
import { computeIndicatorSeries, mergeIndicatorsWithCandles } from "./services/indicators";
import { computeAnalysis } from "./services/signalEngine";

const SYMBOL = "XAU/USD";

function parseInterval(req: Request): CandleInterval {
  return req.query.interval === "1h" ? "1h" : "1day";
}

export async function registerRoutes(app: Express): Promise<Server> {
  app.get("/api/gold/quote", async (req, res) => {
    try {
      const interval = parseInterval(req);
      const quote = await getQuote(interval);
      res.json(quote);
    } catch (error) {
      console.error("[routes] /api/gold/quote failed:", error);
      res.status(500).json({ message: "Failed to fetch quote" });
    }
  });

  app.get("/api/gold/candles", async (req, res) => {
    try {
      const interval = parseInterval(req);
      const { candles, source } = await getMarketData(interval);
      const series = computeIndicatorSeries(candles);
      const points = mergeIndicatorsWithCandles(candles, series);
      res.json({ symbol: SYMBOL, interval, dataSource: source, candles: points });
    } catch (error) {
      console.error("[routes] /api/gold/candles failed:", error);
      res.status(500).json({ message: "Failed to fetch candles" });
    }
  });

  app.get("/api/gold/analysis", async (req, res) => {
    try {
      const interval = parseInterval(req);
      const { candles, source } = await getMarketData(interval);
      const analysis = computeAnalysis(candles, SYMBOL, interval, source);
      res.json(analysis);
    } catch (error) {
      console.error("[routes] /api/gold/analysis failed:", error);
      res.status(500).json({ message: "Failed to compute analysis" });
    }
  });

  const httpServer = createServer(app);
  return httpServer;
}
