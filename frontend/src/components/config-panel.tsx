import { X } from "lucide-react";
import type { MetaResponse } from "@/lib/api";

interface ConfigPanelProps {
  apiKey: string;
  onApiKeyChange: (value: string) => void;
  meta: MetaResponse | null;
  onClose?: () => void;
}

export function ConfigPanel({ apiKey, onApiKeyChange, meta, onClose }: ConfigPanelProps) {
  return (
    <section
      id="config-panel"
      aria-label="Provider settings"
      className="rounded-xl border border-border-subtle bg-surface p-4"
    >
      <div className="mb-3 flex items-center justify-between">
        <h2 className="text-xs font-semibold uppercase tracking-wider text-muted">
          Provider &amp; API Key
        </h2>
        {onClose && (
          <button
            type="button"
            onClick={onClose}
            aria-label="Close settings"
            className="rounded p-1 text-muted transition hover:bg-surface-2 hover:text-foreground focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-accent/60"
          >
            <X className="size-3.5" />
          </button>
        )}
      </div>
      <div className="grid gap-4 sm:grid-cols-[1fr_auto] sm:items-end">
        <div>
          <label htmlFor="api-key" className="mb-1.5 block text-xs font-medium text-muted">
            Google AI Studio key <span className="text-muted/60">(optional)</span>
          </label>
          <input
            id="api-key"
            type="password"
            value={apiKey}
            onChange={(e) => onApiKeyChange(e.target.value)}
            placeholder="Falls back to server key / Ollama"
            className="h-10 w-full rounded-lg border border-border-subtle bg-background px-3 font-mono text-xs outline-none transition placeholder:font-sans placeholder:text-muted/60 focus-visible:border-accent/60 focus-visible:ring-2 focus-visible:ring-accent/20"
          />
        </div>
        <dl className="flex flex-wrap gap-x-6 gap-y-1 text-[11px] text-muted sm:pb-2">
          <div className="flex items-center gap-2">
            <dt>Primary ({meta?.primary_provider ?? "—"}):</dt>
            <dd className="tabular text-foreground/80">{meta?.gemini_model ?? "—"}</dd>
          </div>
          <div className="flex items-center gap-2">
            <dt>Fallback ({meta?.fallback_provider ?? "—"}):</dt>
            <dd className="tabular text-foreground/80">{meta?.ollama_model ?? "—"}</dd>
          </div>
        </dl>
      </div>
      <p className="mt-2.5 text-[11px] text-muted/80">
        Sent per request to the local API and never stored.
      </p>
    </section>
  );
}
