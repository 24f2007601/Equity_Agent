import { ResearchWorkspace } from "@/components/research-workspace";
import { fetchMeta } from "@/lib/api";

export default async function Home() {
  const meta = await fetchMeta();

  return (
    <div className="flex min-h-full flex-col">
      <a
        href="#main-content"
        className="sr-only focus:not-sr-only focus:fixed focus:left-4 focus:top-4 focus:z-50 focus:rounded-md focus:bg-accent focus:px-3 focus:py-2 focus:text-xs focus:font-medium focus:text-background"
      >
        Skip to content
      </a>
      <ResearchWorkspace meta={meta} />
      <footer className="border-t border-border-subtle">
        <div className="mx-auto flex max-w-6xl flex-wrap items-center justify-between gap-2 px-6 py-4 text-[11px] text-muted">
          <span>
            Research output is model-generated and not investment advice. Verify every figure
            before acting on it.
          </span>
          <span className="tabular">
            {meta ? `${meta.gemini_model} · ${meta.ollama_model}` : "API offline"}
          </span>
        </div>
      </footer>
    </div>
  );
}
