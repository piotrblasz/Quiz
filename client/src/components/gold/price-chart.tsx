import { Bar, CartesianGrid, ComposedChart, Line, ReferenceLine, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { Card, CardContent, CardHeader, CardTitle } from "@/components/ui/card";
import type { CandleInterval, ChartPoint, SupportResistanceLevel } from "@shared/types";

function CandlestickShape(props: any) {
  const { x, y, width, height, payload } = props;
  if (!payload || height <= 0) return <g />;
  const { open, close, high, low } = payload as ChartPoint;
  if (high === low) return <g />;

  const isUp = close >= open;
  const color = isUp ? "#22c55e" : "#ef4444";
  const priceToY = (price: number) => y + ((high - price) / (high - low)) * height;
  const bodyTop = priceToY(Math.max(open, close));
  const bodyBottom = priceToY(Math.min(open, close));
  const centerX = x + width / 2;
  const bodyWidth = Math.max(width * 0.55, 1.5);

  return (
    <g>
      <line x1={centerX} x2={centerX} y1={y} y2={y + height} stroke={color} strokeWidth={1} />
      <rect
        x={centerX - bodyWidth / 2}
        y={bodyTop}
        width={bodyWidth}
        height={Math.max(bodyBottom - bodyTop, 1)}
        fill={color}
      />
    </g>
  );
}

function formatTick(time: string, interval: CandleInterval) {
  const d = new Date(time);
  return interval === "1day"
    ? d.toLocaleDateString(undefined, { month: "short", day: "numeric" })
    : d.toLocaleTimeString(undefined, { hour: "2-digit", minute: "2-digit" });
}

interface PriceChartProps {
  data: ChartPoint[];
  interval: CandleInterval;
  levels: SupportResistanceLevel[];
}

export function PriceChart({ data, interval, levels }: PriceChartProps) {
  const chartData = data.map((d) => ({ ...d, range: [d.low, d.high] as [number, number] }));
  const keyLevels = [...levels].sort((a, b) => b.strength - a.strength).slice(0, 4);

  return (
    <Card>
      <CardHeader>
        <CardTitle className="text-base">Price action — XAU/USD</CardTitle>
      </CardHeader>
      <CardContent className="h-[420px]">
        <ResponsiveContainer width="100%" height="100%">
          <ComposedChart data={chartData} margin={{ top: 5, right: 16, bottom: 5, left: 0 }}>
            <CartesianGrid strokeDasharray="3 3" stroke="#334155" opacity={0.3} />
            <XAxis dataKey="time" tickFormatter={(t) => formatTick(t, interval)} minTickGap={40} stroke="#94a3b8" fontSize={11} />
            <YAxis domain={["auto", "auto"]} stroke="#94a3b8" fontSize={11} width={64} />
            <Tooltip
              contentStyle={{ background: "#0f172a", border: "1px solid #334155", fontSize: 12 }}
              labelFormatter={(t) => new Date(t).toLocaleString()}
              formatter={(value: any, name: string) => {
                if (name === "range") return [undefined, undefined] as any;
                return [typeof value === "number" ? value.toFixed(2) : value, name];
              }}
            />
            {keyLevels.map((level) => (
              <ReferenceLine
                key={`${level.type}-${level.price}-${level.label}`}
                y={level.price}
                stroke={level.type === "resistance" ? "#ef4444" : "#22c55e"}
                strokeDasharray="4 4"
                strokeOpacity={0.6}
                label={{
                  value: `${level.type === "resistance" ? "R" : "S"} ${level.price.toFixed(0)}`,
                  position: "right",
                  fill: level.type === "resistance" ? "#ef4444" : "#22c55e",
                  fontSize: 10,
                }}
              />
            ))}
            <Bar dataKey="range" shape={CandlestickShape} isAnimationActive={false} legendType="none" name="Price" />
            <Line type="monotone" dataKey="sma20" stroke="#38bdf8" dot={false} strokeWidth={1.5} name="SMA 20" />
            <Line type="monotone" dataKey="sma50" stroke="#facc15" dot={false} strokeWidth={1.5} name="SMA 50" />
            <Line type="monotone" dataKey="sma200" stroke="#a78bfa" dot={false} strokeWidth={1.5} name="SMA 200" />
          </ComposedChart>
        </ResponsiveContainer>
      </CardContent>
    </Card>
  );
}
