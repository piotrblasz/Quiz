import { AlertTriangle } from "lucide-react";

export function RiskDisclaimer({ text }: { text?: string }) {
  return (
    <div className="flex items-start gap-3 rounded-lg border border-amber-500/40 bg-amber-500/10 p-4 text-sm text-amber-200">
      <AlertTriangle className="mt-0.5 h-5 w-5 shrink-0 text-amber-400" />
      <p>
        <span className="font-semibold text-amber-300">Risk warning: </span>
        {text ??
          "This is not financial advice. Trading gold (XAU/USD) and other forex instruments involves substantial risk of loss. Past performance and technical signals do not guarantee future results."}
      </p>
    </div>
  );
}
