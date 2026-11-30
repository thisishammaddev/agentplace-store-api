# Agentplace — Full-Stack Engineer test task

Role: Full-Stack Engineer, Agentplace (US/SF, worldwide remote, contract, flexible hours,
from $4,000/month). Applied 2026-11-30 ~05:12 PKT to nikita@agentplace.io.
Nikita Stepchenkov replied 2026-11-30 09:18 PKT pointing to the test task on
https://agentplace.io/careers/full-stack-engineer — Muse replied 10:12 PKT confirming
Hammad will build it and send the link + repo + approach note, and asked about a deadline.

**Good news, verified from the posting itself: "There's no time limit. We care about the
result, not how long it took. The Luna model is free to use for the task."**
So there is no deadline pressure — do it when ready, do it well.

## The task (exact, from the Full-Stack posting — not the Backend one)

1. **Build an agent.** Sign up at Agentplace and build an agent for a real business using
   the free Luna model. **Publish it publicly.**
2. **Connect it to an API.** Give the agent at least one capability that depends on an
   external API: a public one, or a small service you build and deploy yourself, such as
   availability, order status, or a price quote.
3. **Explain your approach.** Write a short note on how the pieces fit together, what
   you'd change for production, and where you hit the platform's limits.
4. **Send your results.** Include the published agent link, your code or repository, and
   your note. Email nikita@agentplace.io with subject **"Application: Full-Stack Engineer"**.

## Live links (verified 2026-12-01)

- **Repo:** https://github.com/thisishammaddev/agentplace-store-api
- **API (live on Render, free plan):** https://agentplace-store-api-zerd.onrender.com
  — `/health`, `/products`, `/products/P001`, `/orders/ORD-1001` and
  `/quote?product_id=P002&qty=2` all verified live (see APPROACH_NOTE.md test table).
- **Published agent:** [AGENT LINK — added by Hammad after he builds/publishes the agent
  in his own Agentplace account]

## Fastest path (prepared for you)

- **Business:** a small online electronics store (real-business shape, no invented
  complexity). The agent answers stock, order-status and price-quote questions.
- **API:** `api/main.py` in this folder — FastAPI, 10 products, 5 orders, endpoints
  `GET /health`, `GET /products`, `GET /products/{id}`, `GET /orders/{id}`,
  `GET /quote?product_id=..&qty=..`. Deploy it on Render (same account as the
  ReliefNet backend): new Web Service from this repo/folder, start command
  `uvicorn main:app --host 0.0.0.0 --port $PORT`. Then give the Agentplace agent
  the deployed base URL.
- **Agent:** in the Agentplace builder (free Luna model), one capability per endpoint —
  check stock, check order status, give a price quote. Test: an in-stock product,
  an out-of-stock one (P003 / P008), an unknown product id, an unknown order id.
- **Approach note:** fill in `APPROACH_NOTE.md` (draft already written — replace the
  bracketed bits with the real agent link, API URL and what you actually hit).

## Suggested test log (for the note)

| Check | Expected |
|---|---|
| Stock for P001 (in stock, 14) | Agent quotes 14 in stock |
| Stock for P003 (0 in stock) | Agent says out of stock, offers alternative |
| Order ORD-1001 | "shipped" |
| Order ORD-9999 (unknown) | Agent says it can't find that order, asks to re-check the id |
| Product id "XYZ" (invalid) | Agent handles the 404 gracefully, doesn't invent a product |
| Quote P002 x 2 | $178.00 total |

## What NOT to do

- Don't use the Backend Engineer task (10 products / 10 orders, auth, parameter
  validation) — that's a different role's task. Hammad applied for Full-Stack.
- Don't build the agent for Muse to submit — the agent lives in Hammad's own
  Agentplace account, and the submission email goes from Hammad.
