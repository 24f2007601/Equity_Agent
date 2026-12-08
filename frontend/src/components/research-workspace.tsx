"use client";

import { useMemo, useRef, useState } from "react";
import {
  ClipboardCopy,
  Download,
  Loader2,
  RotateCcw,
  TriangleAlert,
} from "lucide-react";
import { type MetaResponse, streamReport } from "@/lib/api";
import { parseSections, toNseTicker, type SectionKey } from "@/lib/report";
import { cn } from "@/lib/utils";
import { SectionCard } from "@/components/section-card";
import { Markdown } from "@/components/markdown";
import { MetricSkeleton, Skeleton } from "@/components/skeletons";
import { SearchBar } from "@/components/search-bar";
import { ConfigPanel } from "@/components/config-panel";

const SECTION_TITLE: Record<SectionKey, string> = {
  summary: "Executive Summary & Investment Thesis",
  metrics: "Key Financial Metrics & Valuation",
  segments: "Business Segments & Growth Catalysts",
  risks: "Key Risks & Red Flags",
};

export function ResearchWorkspace({ meta }: { meta: MetaResponse | null }) {
  const [stock, setStock] = useState("");
  const [apiKey, setApiKey] = useState("");
  const [markdown, setMarkdown] = useState("");
  const [status, setStatus] = useState<"idle" | "running" | "done" | "error">("idle");
  const [error, setError] = useState<string | null>(null);
  const [copied, setCopied] = useState(false);
  const abortRef = useRef<AbortController | null>(null);

  const sections = useMemo(() => (markdown ? parseSections(markdown) : []), [markdown]);
  const ticker = stock.trim() ? toNseTicker(stock) : null;
  const running = status === "running";

  async function generate() {
    if (!stock.trim() || running) return;
    abortRef.current?.abort();
    const controller = new AbortController();
    abortRef.current = controller;

    setMarkdown("");
    setError(null);
    setStatus("running");

    let failed = false;
    try {
      await streamReport(
        { stock: stock.trim(), api_key: apiKey.trim() || undefined },
        {
          onChunk: (text) => setMarkdown((prev) => prev + text),
          onError: (message) => {
            failed = true;
            setError(message);
            setStatus("error");
          },
        },
        controller.signal,
      );
    } catch (err: unknown) {
      if (err instanceof DOMException && err.name === "AbortError") return;
      failed = true;
      setError(err instanceof Error ? err.message : String(err));
      setStatus("error");
    }

    if (!failed) setStatus("done");
  }

  function reset() {
    abortRef.current?.abort();
    setMarkdown("");
    setError(null);
    setStatus("idle");
  }

  async function copyReport() {
    await navigator.clipboard.writeText(markdown);
    setCopied(true);
    setTimeout(() => setCopied(false), 1500);
  }

  function downloadReport() {
    const blob = new Blob([markdown], { type: "text/markdown" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = `${ticker ?? "report"}_research.md`;
    a.click();
    URL.revokeObjectURL(url);
  }

  return (
    <div className="space-y-8">
      <header className="max-w-2xl">
        <p className="mb-3 inline-flex items-center gap-2 rounded-full border border-border-subtle bg-surface px-3 py-1 text-[11px] uppercase tracking-widest text-muted">
          <span className={cn("size-1.5 rounded-full", meta ? "bg-accent" : "bg-danger")} />
          {meta ? `${meta.primary_provider} live` : "API offline"}
        </p>
        <h1 className="text-3xl font-semibold tracking-tight sm:text-4xl">
          Institutional research, <span className="text-accent">on demand</span>.
        </h1>
        <p className="mt-3 text-sm leading-relaxed text-muted">
          Enter an NSE/BSE company. The agent pulls live market data, retrieves the latest
          annual report context, and writes a four-section research memo.
        </p>
      </header>

      <div className="grid gap-4 lg:grid-cols-[1fr_320px]">
        <SearchBar
          value={stock}
          onChange={setStock}
          onSubmit={() => void generate()}
          running={running}
        />
        <ConfigPanel apiKey={apiKey} onApiKeyChange={setApiKey} meta={meta} />
      </div>

      {error && (
        <div
          role="alert"
          className="flex items-start gap-3 rounded-lg border border-danger/30 bg-danger-dim/60 px-4 py-3 text-sm text-danger"
        >
          <TriangleAlert className="mt-0.5 size-4 shrink-0" />
          <div>
            <p className="font-medium">Report generation failed</p>
            <p className="mt-0.5 text-danger/80">{error}</p>
          </div>
        </div>
      )}

      {status !== "idle" && (
        <section className="space-y-4">
          <div className="flex flex-wrap items-center justify-between gap-3 border-b border-border-subtle pb-3">
            <div className="flex items-center gap-2 text-xs text-muted">
              <span className="tabular text-foreground">{ticker ?? "—"}</span>
              <span aria-hidden>·</span>
              <span>
                {running
                  ? `Writing${sections.length ? ` · ${sections.length}/4 sections` : ""}`
                  : status === "done"
                    ? "Complete"
                    : "Failed"}
              </span>
            </div>
            <div className="flex items-center gap-2">
              <button
                type="button"
                onClick={() => void copyReport()}
                disabled={!markdown}
                className="inline-flex items-center gap-1.5 rounded-md border border-border-subtle px-2.5 py-1.5 text-xs text-muted transition hover:text-foreground disabled:opacity-40"
              >
                <ClipboardCopy className="size-3.5" />
                {copied ? "Copied" : "Copy"}
              </button>
              <button
                type="button"
                onClick={downloadReport}
                disabled={!markdown}
                className="inline-flex items-center gap-1.5 rounded-md border border-border-subtle px-2.5 py-1.5 text-xs text-muted transition hover:text-foreground disabled:opacity-40"
              >
                <Download className="size-3.5" /> .md
              </button>
              <button
                type="button"
                onClick={reset}
                className="inline-flex items-center gap-1.5 rounded-md border border-border-subtle px-2.5 py-1.5 text-xs text-muted transition hover:text-foreground"
              >
                <RotateCcw className="size-3.5" /> Clear
              </button>
            </div>
          </div>

          {sections.length === 0 && running && (
            <>
              <div className="rounded-xl border border-border-subtle bg-surface p-5">
                <MetricSkeleton />
              </div>
              <div className="rounded-xl border border-border-subtle bg-surface p-5">
                <Skeleton lines={5} tone="accent" />
              </div>
            </>
          )}

          {sections.map((section, i) => (
            <SectionCard
              key={section.key}
              index={i + 1}
              title={SECTION_TITLE[section.key]}
              tone={
                section.key === "risks"
                  ? "danger"
                  : section.key === "summary"
                    ? "accent"
                    : "neutral"
              }
              loading={running && i === sections.length - 1}
            >
              <Markdown>{section.body.trim()}</Markdown>
            </SectionCard>
          ))}

          {running && sections.length > 0 && (
            <p className="flex items-center gap-2 px-1 text-xs text-muted">
              <Loader2 className="size-3.5 animate-spin text-accent" />
              Streaming remaining sections…
            </p>
          )}
        </section>
      )}
    </div>
  );
}
