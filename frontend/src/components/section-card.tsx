import { type ReactNode } from "react";
import { cn } from "@/lib/utils";

type Tone = "neutral" | "accent" | "danger";

interface SectionCardProps {
  index: number;
  title: string;
  subtitle?: string;
  tone?: Tone;
  loading?: boolean;
  actions?: ReactNode;
  children: ReactNode;
}

const toneRing: Record<Tone, string> = {
  neutral: "text-muted border-border-subtle",
  accent: "text-accent border-accent/30",
  danger: "text-danger border-danger/30",
};

export function SectionCard({
  index,
  title,
  subtitle,
  tone = "neutral",
  loading,
  actions,
  children,
}: SectionCardProps) {
  return (
    <section
      className={cn(
        "relative rounded-xl border border-border-subtle bg-surface p-5",
        loading && "overflow-hidden",
      )}
    >
      <div className="mb-4 flex items-start justify-between gap-4">
        <div className="flex items-center gap-3">
          <span
            className={cn(
              "flex size-7 shrink-0 items-center justify-center rounded-md border text-[11px] font-semibold tabular",
              toneRing[tone],
            )}
          >
            {String(index).padStart(2, "0")}
          </span>
          <div>
            <h2 className="text-sm font-semibold tracking-tight">{title}</h2>
            {subtitle && <p className="text-xs text-muted">{subtitle}</p>}
          </div>
        </div>
        {actions}
      </div>
      <div className="prose-report">{children}</div>
    </section>
  );
}
