import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import { Badge } from "@/components/ui/badge";
import type { SupportResistanceLevel } from "@shared/types";

export function SupportResistancePanel({ levels, price }: { levels: SupportResistanceLevel[]; price: number }) {
  const sorted = [...levels].sort((a, b) => b.price - a.price);

  return (
    <Card>
      <CardHeader>
        <CardTitle className="text-base">Support & resistance</CardTitle>
      </CardHeader>
      <CardContent className="space-y-2">
        {sorted.map((level) => {
          const distance = ((level.price - price) / price) * 100;
          return (
            <div
              key={`${level.type}-${level.price}-${level.label}`}
              className="flex items-center justify-between rounded-md border border-border/50 px-3 py-2 text-sm"
            >
              <div className="flex items-center gap-2">
                <Badge
                  variant="outline"
                  className={level.type === "resistance" ? "border-red-500/50 text-red-400" : "border-emerald-500/50 text-emerald-400"}
                >
                  {level.type === "resistance" ? "Resistance" : "Support"}
                </Badge>
                <span className="text-muted-foreground">{level.label}</span>
              </div>
              <div className="text-right">
                <div className="font-mono font-medium">${level.price.toFixed(2)}</div>
                <div className="text-xs text-muted-foreground">
                  {distance >= 0 ? "+" : ""}
                  {distance.toFixed(2)}%
                </div>
              </div>
            </div>
          );
        })}
      </CardContent>
    </Card>
  );
}
