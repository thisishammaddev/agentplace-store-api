# Approach note — Agentplace Full-Stack test task (DRAFT — fill in bracketed bits)

**Published agent:** [paste Agentplace link]
**API:** [paste deployed Render URL, e.g. https://agentplace-store-api.onrender.com]
**Repo:** [paste repo link — this folder, or the repo it is pushed to]

## What I built

A store assistant agent for a small online electronics shop, built in Agentplace on the
free Luna model and published publicly. The agent answers three questions using a live
API I built and deployed myself (FastAPI on Render): stock level (`GET /products/{id}`),
order status (`GET /orders/{id}`), and price quotes (`GET /quote`). The API holds
10 sample products and 5 sample orders; it returns a 404 with a plain message for
unknown product/order ids, and the agent is instructed to relay that honestly instead
of inventing an answer.

## How the pieces fit together

Agentplace builder (Luna model, published agent) → my FastAPI service on Render →
in-memory sample catalogue. The agent decides which endpoint a question needs, calls
it with the id the customer gave, and answers from the response. No secrets are
involved: the API is read-only and the data is sample data.

## What I tested

- In-stock product, out-of-stock product, unknown product id, known order, unknown
  order id, and a price quote — [paste the short results table from README.md].
- [Add one line per check with what the agent actually said.]

## What I'd change for production

- Replace in-memory sample data with a real database (Postgres), add auth/API keys,
  rate limiting and request logging, and validate ids server-side before the agent
  ever sees them.
- Add order-write flows (place/cancel) only behind a confirmed customer identity,
  with idempotency keys so a retried request is never created twice.
- Cache stock reads and add a fallback message when the API is unreachable, so the
  agent degrades to "I can't check live stock right now" instead of guessing.

## Where I hit the platform's limits

- [Fill in honestly after building — e.g. anything about tool-call formatting,
  error surfacing, or publishing. If nothing, say so in one line.]
