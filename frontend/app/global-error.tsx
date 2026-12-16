"use client";

type GlobalErrorPageProps = {
  error: Error & { digest?: string };
  reset: () => void;
};

export default function GlobalErrorPage({ error, reset }: GlobalErrorPageProps) {
  return (
    <html lang="en">
      <body style={{ margin: 0, background: "#060d1a", color: "#e8f4f8", fontFamily: "Inter, -apple-system, BlinkMacSystemFont, Segoe UI, sans-serif" }}>
        <main style={{ maxWidth: 640, margin: "2rem auto", padding: "1.25rem" }}>
          <div
            style={{
              background: "linear-gradient(180deg, rgba(13, 28, 53, 0.9) 0%, rgba(10, 22, 40, 0.95) 100%)",
              border: "1px solid #1a3a5c",
              borderRadius: 12,
              padding: "1rem",
            }}
          >
            <h2 style={{ marginTop: 0 }}>Application error</h2>
            <p style={{ color: "#7eb8d4" }}>
              {error.message || "A critical error occurred."}
            </p>
            <button
              onClick={reset}
              type="button"
              style={{
                border: "1px solid transparent",
                borderRadius: 8,
                padding: "0.65rem 0.8rem",
                fontSize: "0.95rem",
                color: "#030810",
                background: "linear-gradient(180deg, #9EEBFF 0%, #63D8FF 100%)",
                cursor: "pointer",
                fontWeight: 600,
              }}
            >
              Try again
            </button>
          </div>
        </main>
      </body>
    </html>
  );
}
