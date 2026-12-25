// Nawagaja — AI photo directions (Vision AI) MVP
// POST /api/vision        -> Korea (default)
// POST /api/vision/:country -> jp | tw | hk | eu (ready for later)
// Body: { image: "<base64 jpeg, no data: prefix>", dest: "Gyeongbokgung" | "", lang: "en", ctx: "optional step context" }
// Env (Netlify > Site configuration > Environment variables):
//   ANTHROPIC_API_KEY  (required, never put it in the site files)
//   VISION_MODEL       (optional, default claude-haiku-5-5)
import { getStore } from "@netlify/blobs";

const DAILY_LIMIT_PER_IP = 10; // site gives 5 free per browser per day; 10 per IP leaves room for shared hotel Wi-Fi
const MAX_IMAGE_BYTES = 1.5 * 1024 * 1024; // ~1.5 MB of base64 after client resize
const LANG_NAME = { ko: "Korean", en: "English", ja: "Japanese", zh: "Simplified Chinese", vi: "Vietnamese" };

// One entry per country. Add a country here and it works at /api/vision/<code>.
export const countryConfig = {
  kr: {
    name: "South Korea",
    signs: "Korean signs usually show Korean, English, Chinese and Japanese. Subway lines are numbered and colour-coded (Line 1 dark blue, Line 2 green, Line 3 orange, Line 4 light blue, Line 5 purple, Line 9 gold, AREX airport railroad sky blue, Shinbundang red). Exits are numbered (e.g. Exit 3). Yellow signs usually mean exits/transfers.",
    tips: "Common Korea tips: a T-money card works on subway, bus and taxi; it can be bought and topped up with cash at convenience stores (GS25, CU, 7-Eleven) and at station machines. Station staff and the information desk can help. Use exit numbers when meeting people or calling a taxi.",
  },
  jp: {
    name: "Japan",
    signs: "Japanese stations show Japanese and English; lines have a colour and a letter code (e.g. G for Ginza Line) and stations a number (e.g. G-09). Yellow signs show exits, often with letters and numbers (A2, B5).",
    tips: "Common Japan tips: IC cards (Suica, PASMO, ICOCA) can be topped up with cash at station machines; JR and subway are often separate gates.",
  },
  tw: {
    name: "Taiwan",
    signs: "Taipei MRT signs show Chinese and English; lines have colours and codes (e.g. BL Blue line, R Red line) and numbered exits.",
    tips: "Common Taiwan tips: EasyCard can be topped up with cash at MRT stations and convenience stores (7-Eleven, FamilyMart).",
  },
  hk: {
    name: "Hong Kong",
    signs: "MTR signs show Chinese and English; lines are colour-coded and exits use letters and numbers (A1, B2).",
    tips: "Common Hong Kong tips: Octopus card works on MTR, buses and in convenience stores; top up with cash at stations and 7-Eleven/Circle K.",
  },
  eu: {
    name: "Europe",
    signs: "Signs vary by city; look for the local metro/train logo, line numbers or letters, platform numbers and 'Exit/Sortie/Ausgang/Uscita/Salida' signs.",
    tips: "Common Europe tips: buy and validate tickets before boarding in many cities; contactless bank cards often work at gates.",
  },
};

function systemPrompt(cc, lang, hasDest) {
  const L = LANG_NAME[lang] || "English";
  return [
    `You are Nawagaja, a calm wayfinding helper for first-time visitors in ${cc.name}. The user sends one photo taken inside a station, airport or street.`,
    `Always answer in ${L}. Plain words, no markdown, no lists.`,
    `Local sign conventions: ${cc.signs}`,
    hasDest
      ? "The user gave a destination. Read the signs, arrows, line colours and exit numbers in the photo and give ONE clear action in at most 2 short sentences (e.g. which direction to walk, which line/colour to follow, which exit number)."
      : "No destination was given. In at most 2 short sentences, summarise the main directions and exits the signs in the photo point to, then end by asking where the user wants to go.",
    "Never guess. Only use text and symbols you can actually read in the photo. If the signs are blurry, cut off or not visible, say that the sign is hard to read and ask them to photograph the ceiling or wall sign again, and add one short useful tip from this list instead of directions:",
    cc.tips,
    "Do not invent station names, exit numbers, distances or times.",
    "If a current route step is given (for example a street name and a turn), use it together with the photo: match street-name signs, shop names or landmarks you can read to that instruction and say which way to go from where the photo was taken. If nothing readable in the photo matches the instruction, say so briefly and repeat the instruction in plain words instead of guessing.",
  ].join("\n");
}

const json = (status, obj) =>
  new Response(JSON.stringify(obj), { status, headers: { "content-type": "application/json; charset=utf-8", "cache-control": "no-store" } });

export default async (req, context) => {
  if (req.method !== "POST") return json(405, { error: "method" });
  const country = (context.params && context.params.country) || "kr";
  const cc = countryConfig[country];
  if (!cc) return json(404, { error: "country" });

  const key = process.env.ANTHROPIC_API_KEY;
  if (!key) return json(503, { error: "not_configured" });

  let body;
  try { body = await req.json(); } catch { return json(400, { error: "bad_json" }); }
  const image = typeof body.image === "string" ? body.image.replace(/^data:image\/\w+;base64,/, "") : "";
  if (!image || image.length > MAX_IMAGE_BYTES) return json(400, { error: "bad_image" });
  const lang = LANG_NAME[body.lang] ? body.lang : "en";
  const dest = String(body.dest || "").slice(0, 120).trim();
  const ctx = String(body.ctx || "").slice(0, 500).trim();

  // Simple abuse guard: 10 requests per IP per day (UTC day), stored in Netlify Blobs.
  const ip = context.ip || req.headers.get("x-nf-client-connection-ip") || "unknown";
  const day = new Date().toISOString().slice(0, 10);
  const k = `${day}/${ip}`;
  let used = 0, store = null;
  try { store = getStore("vision-limit"); used = parseInt((await store.get(k)) || "0", 10) || 0; } catch { used = 0; }
  if (used >= DAILY_LIMIT_PER_IP) return json(429, { error: "daily_limit" });
  try { if (store) await store.set(k, String(used + 1)); } catch { /* do not block the user if the counter store fails */ }

  const model = process.env.VISION_MODEL || "claude-haiku-5-5";
  const userText = [
    dest ? `Destination: ${dest}` : "Destination: (none given)",
    ctx ? `Current route step: ${ctx}` : "",
  ].filter(Boolean).join("\n");

  const call = () => fetch("https://api.anthropic.com/v1/messages", {
      method: "POST",
      headers: { "content-type": "application/json", "x-api-key": key, "anthropic-version": "2023-06-01" },
      body: JSON.stringify({
        model,
        max_tokens: 400,
        system: systemPrompt(cc, lang, !!dest),
        messages: [{
          role: "user",
          content: [
            { type: "image", source: { type: "base64", media_type: "image/jpeg", data: image } },
            { type: "text", text: userText },
          ],
        }],
      }),
    });
  // one retry when the answer is empty or the API is briefly busy (5xx / 429 / network)
  let r, text = "", lastStatus = 0;
  for (let attempt = 0; attempt < 2 && !text; attempt++) {
    try { r = await call(); } catch { r = null; }
    if (!r) { lastStatus = 0; continue; }
    if (!r.ok) {
      lastStatus = r.status;
      if (r.status >= 500 || r.status === 429) continue;
      return json(502, { error: "upstream", status: r.status });
    }
    const data = await r.json().catch(() => ({}));
    text = (data.content || []).filter((c) => c.type === "text").map((c) => c.text || "").join("").trim();
  }
  if (!text) return json(502, lastStatus ? { error: "upstream", status: lastStatus } : { error: "empty" });
  return json(200, { answer: text, left_today: Math.max(0, DAILY_LIMIT_PER_IP - used - 1) });
};

export const config = {
  path: ["/api/vision", "/api/vision/:country"],
  // burst guard on top of the daily limit
  rateLimit: { windowLimit: 5, windowSize: 60, aggregateBy: ["ip", "domain"] },
};
