import { ArrowDownRight, ArrowUpRight } from "lucide-react";
import { Card, CardContent } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import type { AnalysisResult } from "@shared/types";

const trendStyles: Record<string, string> = {
  bullish: "bg-emerald-500/15 text-emerald-400 border-emerald-500/40",
  bearish: "bg-red-500/15 text-red-400 border-red-500/40",
  neutral: "bg-slate-500/15 text-slate-300 border-slate-500/40",
};

const confidenceBarStyles: Record<string, string> = {
  bullish: "bg-emerald-500",
  bearish: "bg-red-500",
  neutral: "bg-slate-400",
};

export function TrendBanner({ analysis }: { analysis: AnalysisResult }) {
  const isUp = analysis.change >= 0;

  return (
    <Card className="border-border/60">
      <CardContent className="flex flex-col gap-4 p-6 sm:flex-row sm:items-center sm:justify-between">
        <div>
          <div className="flex items-baseline gap-3">
            <span className="text-3xl font-bold tracking-tight">${analysis.price.toFixed(2)}</span>
            <span className={`flex items-center gap-1 text-sm font-medium ${isUp ? "text-emerald-400" : "text-red-400"}`}>
              {isUp ? <ArrowUpRight className="h-4 w-4" /> : <ArrowDownRight className="h-4 w-4" />}
              {isUp ? "+" : ""}
              {analysis.change.toFixed(2)} ({analysis.changePercent.toFixed(2)}%)
            </span>
          </div>
          <p className="mt-1 text-xs text-muted-foreground">
            {analysis.symbol} &middot; as of {new Date(analysis.asOf).toLocaleString()}
          </p>
        </div>

        <div className="flex flex-wrap items-center gap-3">
          <Badge variant="outline" className={`px-3 py-1 text-sm capitalize ${trendStyles[analysis.trend]}`}>
            {analysis.trend}
          </Badge>
          <Badge variant="outline" className="flex items-center gap-1 px-3 py-1 text-sm">
            Bias:
            {analysis.bias === "up" ? (
              <span className="flex items-center gap-0.5 text-emerald-400">
                <ArrowUpRight className="h-3.5 w-3.5" />
                Up
              </span>
            ) : (
              <span className="flex items-center gap-0.5 text-red-400">
                <ArrowDownRight className="h-3.5 w-3.5" />
                Down
              </span>
            )}
          </Badge>
          <div className="flex items-center gap-2">
            <span className="text-xs text-muted-foreground">Confidence</span>
            <div className="h-2 w-24 overflow-hidden rounded-full bg-muted">
              <div
                className={`h-full ${confidenceBarStyles[analysis.trend]}`}
                style={{ width: `${analysis.confidence}%` }}
              />
            </div>
            <span className="text-xs font-medium">{analysis.confidence}%</span>
          </div>
        </div>
      </CardContent>
    </Card>
  );
}
