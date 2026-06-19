import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import type { SignalExplanation } from "@shared/types";

const directionStyles: Record<string, string> = {
  bullish: "border-emerald-500/50 text-emerald-400",
  bearish: "border-red-500/50 text-red-400",
  neutral: "border-slate-500/50 text-slate-300",
};

export function SignalExplanationPanel({ signals }: { signals: SignalExplanation[] }) {
  return (
    <Card>
      <CardHeader>
        <CardTitle className="text-base">Why this signal?</CardTitle>
      </CardHeader>
      <CardContent className="space-y-3">
        {signals.map((signal, i) => (
          <div key={i} className="flex items-start gap-3 rounded-md border border-border/50 p-3">
            <Badge variant="outline" className={`mt-0.5 shrink-0 capitalize ${directionStyles[signal.direction]}`}>
              {signal.direction}
            </Badge>
            <div>
              <div className="text-sm font-medium">{signal.indicator}</div>
              <p className="text-sm text-muted-foreground">{signal.detail}</p>
            </div>
          </div>
        ))}
      </CardContent>
    </Card>
  );
}
