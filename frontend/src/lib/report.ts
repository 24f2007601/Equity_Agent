export type SectionKey = "summary" | "metrics" | "segments" | "risks";

export interface ReportSection {
  key: SectionKey;
  title: string;
  body: string;
}

const SECTION_DEFS: { key: SectionKey; title: string; pattern: RegExp }[] = [
  { key: "summary", title: "Executive Summary & Investment Thesis", pattern: /executive summary/i },
  { key: "metrics", title: "Key Financial Metrics & Valuation", pattern: /financial metrics/i },
  { key: "segments", title: "Business Segments & Growth Catalysts", pattern: /growth catalysts/i },
  { key: "risks", title: "Key Risks & Red Flags", pattern: /risks/i },
];

/** Split streamed markdown into the four sections the system prompt mandates. */
export function parseSections(markdown: string): ReportSection[] {
  const lines = markdown.split("\n");
  const sections: ReportSection[] = [];
  let current: ReportSection | null = null;

  for (const line of lines) {
    if (/^#{1,3}\s/.test(line) && !/^##\s*\d+(\.\d+)?\s*$/.test(line.trim())) {
      const def = SECTION_DEFS.find((d) => d.pattern.test(line));
      if (def) {
        current = { key: def.key, title: def.title, body: "" };
        sections.push(current);
        continue;
      }
    }
    if (current) current.body += line + "\n";
  }

  if (sections.length === 0) {
    return [{ key: "summary", title: "Research Report", body: markdown }];
  }
  // Keep sections in canonical order even if the model reorders them.
  const order = SECTION_DEFS.map((d) => d.key);
  return sections.sort((a, b) => order.indexOf(a.key) - order.indexOf(b.key));
}

/** "Reliance" -> "RELIANCE.NS", matching services/data_fetcher.py:27-29. */
export function toNseTicker(input: string): string {
  const clean = input.trim().toUpperCase().replace(/\s+/g, "");
  return clean.endsWith(".NS") ? clean : `${clean}.NS`;
}
