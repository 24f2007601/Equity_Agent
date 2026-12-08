import { toNseTicker } from "@/lib/report";

interface SearchBarProps {
  value: string;
  onChange: (value: string) => void;
  onSubmit: () => void;
  running: boolean;
}

const QUICK_PICKS = ["Reliance", "HDFC Bank", "Tata Motors", "ITC", "Zomato"];

export function SearchBar({ value, onChange, onSubmit, running }: SearchBarProps) {
  const ticker = value.trim() ? toNseTicker(value) : null;

  return (
    <form
      className="rounded-xl border border-border-subtle bg-surface p-4"
      onSubmit={(e) => {
        e.preventDefault();
        onSubmit();
      }}
    >
      <label htmlFor="stock" className="mb-2 block text-xs font-medium text-muted">
        Company
      </label>
      <div className="flex flex-col gap-2 sm:flex-row">
        <div className="relative flex-1">
          <input
            id="stock"
            value={value}
            onChange={(e) => onChange(e.target.value)}
            placeholder="e.g., Reliance, Tata Motors, ITC"
            autoComplete="off"
            maxLength={50}
            className="h-11 w-full rounded-lg border border-border-subtle bg-background px-3 pr-24 text-sm outline-none transition placeholder:text-muted/60 focus:border-accent/60 focus:ring-2 focus:ring-accent/15"
          />
          {ticker && (
            <span className="pointer-events-none absolute right-3 top-1/2 -translate-y-1/2 rounded border border-border-subtle px-1.5 py-0.5 text-[10px] tabular text-muted">
              {ticker}
            </span>
          )}
        </div>
        <button
          type="submit"
          disabled={running || !value.trim()}
          className="inline-flex h-11 items-center justify-center gap-2 rounded-lg bg-accent px-4 text-sm font-medium text-background transition hover:brightness-110 disabled:cursor-not-allowed disabled:opacity-50"
        >
          {running ? (
            <>
              <span className="size-3.5 animate-spin rounded-full border-2 border-background/40 border-t-background" />
              Researching
            </>
          ) : (
            "Generate report"
          )}
        </button>
      </div>
      <div className="mt-3 flex flex-wrap items-center gap-1.5">
        <span className="mr-1 text-[11px] text-muted">Try</span>
        {QUICK_PICKS.map((pick) => (
          <button
            key={pick}
            type="button"
            onClick={() => onChange(pick)}
            className="rounded-md border border-border-subtle px-2 py-1 text-[11px] text-muted transition hover:border-accent/40 hover:text-foreground"
          >
            {pick}
          </button>
        ))}
      </div>
    </form>
  );
}
