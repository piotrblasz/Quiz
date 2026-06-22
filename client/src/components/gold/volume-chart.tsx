import { Bar, BarChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import type { ChartPoint } from "@shared/types";

export function VolumeChart({ data }: { data: ChartPoint[] }) {
  const hasVolume = data.some((d) => typeof d.volume === "number");

  return (
    <Card>
      <CardHeader>
        <CardTitle className="text-base">Volume</CardTitle>
      </CardHeader>
      <CardContent className="h-[160px]">
        {hasVolume ? (
          <ResponsiveContainer width="100%" height="100%">
            <BarChart data={data} margin={{ top: 5, right: 16, bottom: 5, left: 0 }}>
              <CartesianGrid strokeDasharray="3 3" stroke="#334155" opacity={0.3} />
              <XAxis dataKey="time" hide />
              <YAxis stroke="#94a3b8" fontSize={11} width={48} />
              <Tooltip contentStyle={{ background: "#0f172a", border: "1px solid #334155", fontSize: 12 }} />
              <Bar dataKey="volume" fill="#64748b" isAnimationActive={false} />
            </BarChart>
          </ResponsiveContainer>
        ) : (
          <div className="flex h-full items-center justify-center px-6 text-center text-sm text-muted-foreground">
            Volume data is not available for this symbol/data source — spot XAU/USD has no centralized exchange volume.
          </div>
        )}
      </CardContent>
    </Card>
  );
}
