# Approach note — Agentplace Full-Stack test task

**Published agent:** https://bf0sggwarf6d.run.agentplace.io
**API:** https://agentplace-store-api-zerd.onrender.com
**Repo:** https://github.com/thisishammaddev/agentplace-store-api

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

Live API verification (2026-12-01, against https://agentplace-store-api-zerd.onrender.com):

| Check | Result |
|---|---|
| GET /health | 200 `{"ok": true, "service": "agentplace-store-api"}` |
| GET /products | 200 — 10 products |
| GET /products/P001 | 200 — Wireless Headphones, $59.99, stock 14 |
| GET /products/P003 | 200 — USB-C Hub 7-in-1, stock 0 (out of stock) |
| GET /products/XYZ | 404 — "Unknown product id: XYZ" |
| GET /orders/ORD-1001 | 200 — status "shipped" |
| GET /orders/ORD-9999 | 404 — "Unknown order id: ORD-9999" |
| GET /quote?product_id=P002&qty=2 | 200 — total $178.00, in stock |

Agent-level checks (verified on the published agent, 2026-12-01):

| Question asked to the agent | Agent's answer |
|---|---|
| "How many units of product P001 are in stock?" | "P001 — Wireless Headphones: 14 units are currently in stock." |
| "What is the status of order ORD-1001?" | "Order ORD-1001 is shipped. It contains P001 and the order total is $59.99 USD." |
| "Give me a price quote for 2 units of product P002." | "2 × P002 — Mechanical Keyboard. Unit price: $89.00 USD. Total: $178.00 USD. In stock (7 units)." |

## What I'd change for production

- Replace in-memory sample data with a real database (Postgres), add auth/API keys,
  rate limiting and request logging, and validate ids server-side before the agent
  ever sees them.
- Add order-write flows (place/cancel) only behind a confirmed customer identity,
  with idempotency keys so a retried request is never created twice.
- Cache stock reads and add a fallback message when the API is unreachable, so the
  agent degrades to "I can't check live stock right now" instead of guessing.

## Where I hit the platform's limits

- The builder configured the API tools from a natural-language description rather than
  an imported OpenAPI spec, so I verified every endpoint end-to-end through the
  published agent before submitting — all three returned the live API values.
- Minor surfacing nuance: a stock answer gives the quantity but does not volunteer the
  unit price unless the customer asks for a quote.
