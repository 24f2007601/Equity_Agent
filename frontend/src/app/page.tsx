import { Header } from "@/components/header";
import { ResearchWorkspace } from "@/components/research-workspace";
import { fetchMeta } from "@/lib/api";

export default async function Home() {
  const meta = await fetchMeta();

  return (
    <div className="flex min-h-full flex-col">
      <Header meta={meta} />
      <main className="relative flex-1">
        <div className="grid-bg pointer-events-none absolute inset-x-0 top-0 h-72" />
        <div className="relative mx-auto max-w-6xl px-6 pb-24 pt-12">
          <ResearchWorkspace meta={meta} />
        </div>
      </main>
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
