import Link from "next/link";
import { CandlestickChart, SlidersHorizontal } from "lucide-react";
import type { MetaResponse } from "@/lib/api";
import { cn } from "@/lib/utils";

interface HeaderProps {
  meta: MetaResponse | null;
  settingsOpen?: boolean;
  onToggleSettings?: () => void;
  hasCustomKey?: boolean;
}

export function Header({
  meta,
  settingsOpen = false,
  onToggleSettings,
  hasCustomKey = false,
}: HeaderProps) {
  return (
    <header className="sticky top-0 z-20 border-b border-border-subtle bg-background/90 backdrop-blur">
      <div className="mx-auto flex h-14 max-w-6xl items-center justify-between px-6">
        <Link href="/" className="flex items-center gap-2.5 rounded-md focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-accent/60">
          <span className="flex size-7 items-center justify-center rounded-md bg-accent-dim text-accent">
            <CandlestickChart className="size-4" />
          </span>
          <span className="text-sm font-semibold tracking-tight">Equity Desk</span>
          <span className="hidden rounded border border-border-subtle px-1.5 py-0.5 text-[10px] uppercase tracking-widest text-muted sm:inline">
            NSE / BSE
          </span>
        </Link>
        <div className="flex items-center gap-3 text-xs text-muted">
          <span className="hidden items-center gap-1.5 sm:flex">
            <span className={cn("size-1.5 rounded-full", meta ? "bg-accent" : "bg-danger")} />
            {meta ? `${meta.primary_provider} · ${meta.fallback_provider} fallback` : "API offline"}
          </span>
          {onToggleSettings && (
            <button
              type="button"
              onClick={onToggleSettings}
              aria-expanded={settingsOpen}
              aria-controls="config-panel"
              className={cn(
                "inline-flex items-center gap-1.5 rounded-lg border px-2.5 py-1.5 text-xs font-medium transition focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-accent/60",
                settingsOpen
                  ? "border-accent/50 bg-accent-dim/40 text-foreground"
                  : "border-border-subtle bg-surface text-muted hover:text-foreground",
              )}
            >
              <SlidersHorizontal className="size-3.5" />
              <span>Settings</span>
              {hasCustomKey && <span className="size-1.5 rounded-full bg-accent" title="Custom API key set" />}
            </button>
          )}
        </div>
      </div>
    </header>
  );
}
