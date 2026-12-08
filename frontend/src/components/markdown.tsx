import ReactMarkdown from "react-markdown";
import remarkGfm from "remark-gfm";

export function Markdown({ children }: { children: string }) {
  return (
    <ReactMarkdown
      remarkPlugins={[remarkGfm]}
      components={{
        h3: ({ children }) => (
          <h3 className="mb-2 mt-4 text-xs font-semibold uppercase tracking-wider text-muted">
            {children}
          </h3>
        ),
        p: ({ children }) => (
          <p className="mb-3 text-sm leading-relaxed text-foreground/90">{children}</p>
        ),
        ul: ({ children }) => (
          <ul className="mb-3 list-disc space-y-1.5 pl-5 text-sm leading-relaxed text-foreground/90">
            {children}
          </ul>
        ),
        ol: ({ children }) => (
          <ol className="mb-3 list-decimal space-y-1.5 pl-5 text-sm leading-relaxed text-foreground/90">
            {children}
          </ol>
        ),
        strong: ({ children }) => (
          <strong className="font-semibold text-foreground">{children}</strong>
        ),
        table: ({ children }) => (
          <div className="mb-3 overflow-x-auto rounded-lg border border-border-subtle">
            <table className="w-full text-sm tabular">{children}</table>
          </div>
        ),
        th: ({ children }) => (
          <th className="border-b border-border-subtle bg-surface-2 px-3 py-2 text-left text-xs font-medium text-muted">
            {children}
          </th>
        ),
        td: ({ children }) => (
          <td className="border-b border-border-subtle/60 px-3 py-2 text-foreground/80">
            {children}
          </td>
        ),
        blockquote: ({ children }) => (
          <blockquote className="mb-3 border-l-2 border-accent/40 pl-3 text-sm italic text-muted">
            {children}
          </blockquote>
        ),
        code: ({ children }) => (
          <code className="rounded bg-surface-2 px-1 py-0.5 font-mono text-xs text-accent">
            {children}
          </code>
        ),
        a: ({ href, children }) => (
          <a
            href={href}
            target="_blank"
            rel="noreferrer"
            className="text-accent underline decoration-accent/40 underline-offset-2 hover:decoration-accent"
          >
            {children}
          </a>
        ),
      }}
    >
      {children}
    </ReactMarkdown>
  );
}
