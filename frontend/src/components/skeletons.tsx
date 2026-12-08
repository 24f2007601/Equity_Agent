interface SkeletonProps {
  lines?: number;
  tone?: "neutral" | "accent";
}

export function Skeleton({ lines = 4, tone = "neutral" }: SkeletonProps) {
  const widths = ["92%", "84%", "96%", "70%", "88%", "78%"];
  return (
    <div className="space-y-2.5" aria-hidden>
      {Array.from({ length: lines }).map((_, i) => (
        <div
          key={i}
          className="shimmer h-3 rounded-full bg-surface-2"
          style={{ width: widths[i % widths.length] }}
        >
          {tone === "accent" && <span className="sr-only">loading</span>}
        </div>
      ))}
    </div>
  );
}

export function MetricSkeleton() {
  return (
    <div className="grid grid-cols-2 gap-3 sm:grid-cols-4" aria-hidden>
      {Array.from({ length: 4 }).map((_, i) => (
        <div key={i} className="shimmer rounded-lg border border-border-subtle bg-surface p-3">
          <div className="mb-2 h-2 w-16 rounded-full bg-surface-2" />
          <div className="h-4 w-20 rounded-full bg-surface-2" />
        </div>
      ))}
    </div>
  );
}
