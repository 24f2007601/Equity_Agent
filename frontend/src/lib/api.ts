export interface StreamHandlers {
  onChunk: (text: string) => void;
  onError: (message: string) => void;
}

export interface MetaResponse {
  primary_provider: string;
  fallback_provider: string;
  gemini_model: string;
  ollama_model: string;
}

const SERVER_API_ORIGIN = process.env.API_ORIGIN ?? "http://127.0.0.1:8000";

export async function fetchMeta(): Promise<MetaResponse | null> {
  const url = typeof window === "undefined" ? `${SERVER_API_ORIGIN}/meta` : "/api/meta";
  try {
    const res = await fetch(url, { cache: "no-store" });
    if (!res.ok) return null;
    return (await res.json()) as MetaResponse;
  } catch {
    return null;
  }
}

/** Reads the SSE stream from POST /api/report (api/main.py). */
export async function streamReport(
  payload: { stock: string; api_key?: string },
  { onChunk, onError }: StreamHandlers,
  signal?: AbortSignal,
): Promise<void> {
  const res = await fetch("/api/report", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
    signal,
  });

  if (!res.ok || !res.body) {
    // Validation errors come back as FastAPI's {"detail": "..."} JSON.
    const detail = await res
      .json()
      .then((body: { detail?: unknown }) =>
        Array.isArray(body.detail) ? "Input rejected by the server." : String(body.detail),
      )
      .catch(() => "");
    onError(detail || `Request failed (${res.status}). Is the API running on :8000?`);
    return;
  }

  const reader = res.body.getReader();
  const decoder = new TextDecoder();
  let buffer = "";

  while (true) {
    const { done, value } = await reader.read();
    if (done) break;
    buffer += decoder.decode(value, { stream: true });

    const frames = buffer.split("\n\n");
    buffer = frames.pop() ?? "";

    for (const frame of frames) {
      let event = "message";
      const dataLines: string[] = [];
      for (const line of frame.split("\n")) {
        if (line.startsWith("event:")) event = line.slice(6).trim();
        else if (line.startsWith("data:")) dataLines.push(line.slice(5).replace(/^ /, ""));
      }
      // The backend escapes newlines inside a frame as the literal \n sequence.
      const data = dataLines.join("\n").replace(/\\n/g, "\n");
      if (!data || data === "[DONE]") continue;
      if (event === "error") onError(data);
      else onChunk(data);
    }
  }
}
