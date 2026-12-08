import type { MetaResponse } from "@/lib/api";

export function ConfigPanel({
  apiKey,
  onApiKeyChange,
  meta,
}: {
  apiKey: string;
  onApiKeyChange: (value: string) => void;
  meta: MetaResponse | null;
}) {
  return (
    <div id="config" className="rounded-xl border border-border-subtle bg-surface p-4">
      <label htmlFor="api-key" className="mb-2 block text-xs font-medium text-muted">
        Google AI Studio key <span className="text-muted/60">(optional)</span>
      </label>
      <input
        id="api-key"
        type="password"
        value={apiKey}
        onChange={(e) => onApiKeyChange(e.target.value)}
        placeholder="Falls back to server key / Ollama"
        className="h-10 w-full rounded-lg border border-border-subtle bg-background px-3 font-mono text-xs outline-none transition placeholder:font-sans placeholder:text-muted/60 focus:border-accent/60 focus:ring-2 focus:ring-accent/15"
      />
      <dl className="mt-3 space-y-1.5 text-[11px] text-muted">
        <div className="flex justify-between">
          <dt>Primary ({meta?.primary_provider ?? "—"})</dt>
          <dd className="tabular text-foreground/80">{meta?.gemini_model ?? "—"}</dd>
        </div>
        <div className="flex justify-between">
          <dt>Fallback ({meta?.fallback_provider ?? "—"})</dt>
          <dd className="tabular text-foreground/80">{meta?.ollama_model ?? "—"}</dd>
        </div>
      </dl>
      <p className="mt-3 border-t border-border-subtle pt-3 text-[11px] leading-relaxed text-muted/80">
        The key is sent per request to the local API and never stored.
      </p>
    </div>
  );
}
