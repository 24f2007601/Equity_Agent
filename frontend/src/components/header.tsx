import Link from "next/link";
import { CandlestickChart } from "lucide-react";
import type { MetaResponse } from "@/lib/api";

export function Header({ meta }: { meta: MetaResponse | null }) {
  return (
    <header className="sticky top-0 z-20 border-b border-border-subtle bg-background/80 backdrop-blur">
      <div className="mx-auto flex h-14 max-w-6xl items-center justify-between px-6">
        <Link href="/" className="flex items-center gap-2.5">
          <span className="flex size-7 items-center justify-center rounded-md bg-accent-dim text-accent">
            <CandlestickChart className="size-4" />
          </span>
          <span className="text-sm font-semibold tracking-tight">Equity Desk</span>
          <span className="hidden rounded border border-border-subtle px-1.5 py-0.5 text-[10px] uppercase tracking-widest text-muted sm:inline">
            NSE / BSE
          </span>
        </Link>
        <nav className="flex items-center gap-4 text-xs text-muted">
          {meta && (
            <span className="hidden items-center gap-1.5 md:flex">
              <span className="size-1.5 rounded-full bg-accent" />
              {meta.primary_provider} / {meta.fallback_provider} fallback
            </span>
          )}
          <Link href="#config" className="hover:text-foreground">
            Config
          </Link>
        </nav>
      </div>
    </header>
  );
}
