import { Bar, CartesianGrid, Cell, ComposedChart, Line, ReferenceLine, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import type { ChartPoint } from "@shared/types";

export function MacdChart({ data }: { data: ChartPoint[] }) {
  return (
    <Card>
      <CardHeader>
        <CardTitle className="text-base">MACD (12, 26, 9)</CardTitle>
      </CardHeader>
      <CardContent className="h-[200px]">
        <ResponsiveContainer width="100%" height="100%">
          <ComposedChart data={data} margin={{ top: 5, right: 16, bottom: 5, left: 0 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="#334155" opacity={0.3} />
            <XAxis dataKey="time" hide />
            <YAxis stroke="#94a3b8" fontSize={11} width={48} />
            <Tooltip
              contentStyle={{ background: "#0f172a", border: "1px solid #334155", fontSize: 12 }}
              labelFormatter={(t) => new Date(t).toLocaleString()}
            />
            <ReferenceLine y={0} stroke="#475569" />
            <Bar dataKey="macdHistogram" name="Histogram" isAnimationActive={false}>
              {data.map((d, i) => (
                <Cell key={i} fill={(d.macdHistogram ?? 0) >= 0 ? "#22c55e" : "#ef4444"} />
              ))}
            </Bar>
            <Line type="monotone" dataKey="macd" stroke="#38bdf8" dot={false} strokeWidth={1.5} name="MACD" />
            <Line type="monotone" dataKey="macdSignal" stroke="#facc15" dot={false} strokeWidth={1.5} name="Signal" />
          </ComposedChart>
        </ResponsiveContainer>
      </CardContent>
    </Card>
  );
}
