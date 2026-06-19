import { useState } from "react";
import { RefreshCw } from "lucide-react";
import { Badge } from "@/components/ui/badge";
import { Button } from "@/components/ui/button";
import { Tabs, TabsList, TabsTrigger } from "@/components/ui/tabs";
import { TrendBanner } from "@/components/gold/trend-banner";
import { PriceChart } from "@/components/gold/price-chart";
import { RsiChart } from "@/components/gold/rsi-chart";
import { MacdChart } from "@/components/gold/macd-chart";
import { VolumeChart } from "@/components/gold/volume-chart";
import { SupportResistancePanel } from "@/components/gold/support-resistance-panel";
import { SignalExplanationPanel } from "@/components/gold/signal-explanation-panel";
import { RiskDisclaimer } from "@/components/gold/risk-disclaimer";
import { useGoldAnalysis, useGoldCandles } from "@/hooks/use-gold-analysis";
import type { CandleInterval } from "@shared/types";

export default function GoldDashboard() {
  const [interval, setInterval] = useState<CandleInterval>("1day");
  const analysisQuery = useGoldAnalysis(interval);
  const candlesQuery = useGoldCandles(interval);

  const isLoading = analysisQuery.isLoading || candlesQuery.isLoading;
  const isError = analysisQuery.isError || candlesQuery.isError;

  return (
    <div className="min-h-screen bg-background px-4 py-6 sm:px-8">
      <div className="mx-auto max-w-6xl space-y-6">
        <header className="flex flex-col gap-4 sm:flex-row sm:items-center sm:justify-between">
          <div>
            <h1 className="text-2xl font-bold tracking-tight">Gold (XAU/USD) Forex Analyzer</h1>
            <p className="text-sm text-muted-foreground">Technical trend, price action &amp; trading bias dashboard</p>
          </div>
          <div className="flex flex-wrap items-center gap-3">
            {analysisQuery.data && (
              <Badge variant="outline" className="capitalize">
                {analysisQuery.data.dataSource === "live" ? "Live data" : "Simulated data"}
              </Badge>
            )}
            <Tabs value={interval} onValueChange={(v) => setInterval(v as CandleInterval)}>
              <TabsList>
                <TabsTrigger value="1day">Daily</TabsTrigger>
                <TabsTrigger value="1h">1-Hour</TabsTrigger>
              </TabsList>
            </Tabs>
            <Button
              variant="outline"
              size="icon"
              aria-label="Refresh data"
              onClick={() => {
                analysisQuery.refetch();
                candlesQuery.refetch();
              }}
            >
              <RefreshCw className="h-4 w-4" />
            </Button>
          </div>
        </header>

        <RiskDisclaimer />

        {isLoading && <div className="text-sm text-muted-foreground">Loading market data…</div>}
        {isError && <div className="text-sm text-red-400">Failed to load gold market data. Please try again.</div>}

        {analysisQuery.data && candlesQuery.data && (
          <>
            <TrendBanner analysis={analysisQuery.data} />

            <div className="grid gap-6 lg:grid-cols-3">
              <div className="lg:col-span-2">
                <PriceChart data={candlesQuery.data.candles} interval={interval} levels={analysisQuery.data.supportResistance} />
              </div>
              <SupportResistancePanel levels={analysisQuery.data.supportResistance} price={analysisQuery.data.price} />
            </div>

            <div className="grid gap-6 lg:grid-cols-2">
              <RsiChart data={candlesQuery.data.candles} />
              <MacdChart data={candlesQuery.data.candles} />
            </div>

            <VolumeChart data={candlesQuery.data.candles} />

            <SignalExplanationPanel signals={analysisQuery.data.signals} />
          </>
        )}

        <footer className="pt-4 text-center text-xs text-muted-foreground">
          {analysisQuery.data?.disclaimer ?? "Not financial advice. For educational purposes only."}
        </footer>
      </div>
    </div>
  );
}
