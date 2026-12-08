"use client";

import { useEffect, useRef } from "react";
import { Square } from "lucide-react";
import { toNseTicker } from "@/lib/report";

interface SearchBarProps {
  value: string;
  onChange: (value: string) => void;
  onSubmit: () => void;
  onStop: () => void;
  running: boolean;
}

const QUICK_PICKS = ["Reliance", "TCS", "HDFC Bank", "Infosys", "ITC"];

export function SearchBar({ value, onChange, onSubmit, onStop, running }: SearchBarProps) {
  const inputRef = useRef<HTMLInputElement>(null);
  const ticker = value.trim() ? toNseTicker(value) : null;

  useEffect(() => {
    function onKeyDown(e: KeyboardEvent) {
      if (e.key === "/" && !e.metaKey && !e.ctrlKey && !e.altKey) {
        const tag = (e.target as HTMLElement | null)?.tagName;
        if (tag === "INPUT" || tag === "TEXTAREA") return;
        e.preventDefault();
        inputRef.current?.focus();
      }
    }
    window.addEventListener("keydown", onKeyDown);
    return () => window.removeEventListener("keydown", onKeyDown);
  }, []);

  return (
    <form
      className="rounded-xl border border-border-subtle bg-surface p-4"
      onSubmit={(e) => {
        e.preventDefault();
        onSubmit();
      }}
    >
      <div className="mb-2 flex items-center justify-between">
        <label htmlFor="stock" className="text-xs font-medium text-muted">
          NSE / BSE Company or Ticker
        </label>
        <span className="hidden text-[11px] text-muted/70 sm:inline">
          Press <kbd className="rounded border border-border-subtle bg-background px-1.5 py-0.5 font-mono text-[10px]">/</kbd> to focus
        </span>
      </div>
      <div className="flex flex-col gap-2 sm:flex-row">
        <div className="relative flex-1">
          <input
            ref={inputRef}
            id="stock"
            value={value}
            onChange={(e) => onChange(e.target.value)}
            placeholder="e.g., Reliance, TCS, HDFCBANK"
            autoComplete="off"
            maxLength={50}
            className="h-11 w-full rounded-lg border border-border-subtle bg-background px-3 pr-24 text-sm outline-none transition placeholder:text-muted/60 focus-visible:border-accent/60 focus-visible:ring-2 focus-visible:ring-accent/20"
          />
          {ticker && (
            <span className="pointer-events-none absolute right-3 top-1/2 -translate-y-1/2 rounded border border-border-subtle px-1.5 py-0.5 text-[10px] tabular text-muted">
              {ticker}
            </span>
          )}
        </div>
        {running ? (
          <button
            type="button"
            onClick={onStop}
            className="inline-flex h-11 items-center justify-center gap-2 rounded-lg border border-danger/40 bg-danger-dim/60 px-4 text-sm font-medium text-danger transition hover:bg-danger-dim focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-danger/60"
          >
            <Square className="size-3.5 fill-current" />
            Stop
          </button>
        ) : (
          <button
            type="submit"
            disabled={!value.trim()}
            className="inline-flex h-11 items-center justify-center gap-2 rounded-lg bg-accent px-5 text-sm font-medium text-background transition hover:brightness-110 focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-accent/60 disabled:cursor-not-allowed disabled:opacity-50"
          >
            Generate report
          </button>
        )}
      </div>
      <div className="mt-3 flex flex-wrap items-center gap-1.5">
        <span className="mr-1 text-[11px] text-muted">Quick picks</span>
        {QUICK_PICKS.map((pick) => (
          <button
            key={pick}
            type="button"
            onClick={() => onChange(pick)}
            className="rounded-md border border-border-subtle px-2 py-1 text-[11px] text-muted transition hover:border-accent/40 hover:text-foreground focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-accent/60"
          >
            {pick}
          </button>
        ))}
      </div>
    </form>
  );
}
