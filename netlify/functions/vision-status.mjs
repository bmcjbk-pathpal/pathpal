// Nawagaja — tells the site whether photo directions are switched on (API key present).
// GET /api/vision-status -> { ready: true|false }. No secrets are returned.
export default async () =>
  new Response(JSON.stringify({ ready: !!process.env.ANTHROPIC_API_KEY }), {
    status: 200,
    headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" },
  });

export const config = { path: "/api/vision-status" };
