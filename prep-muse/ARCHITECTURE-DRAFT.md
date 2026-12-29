# ARCHITECTURE DRAFT — synthetic, labelled draft, NOT Carlo's step-03 ARCHITECTURE.md

> **PREP ONLY — prepared by Muse 2026-12-30 for Carlo. NOT graded work, NOT evidence.
> No run, trace, score, eval, screenshot, defence or interview is claimed. Synthetic / blank where stated.
> Carlo must decide, build, run and write the real step work himself in the step folders, design call committed before code.

> Muse draft reusing Carlo Part I Stockroom MCP context for Carlo to react to.
> Carlo must write the graded ARCHITECTURE.md himself in step 3; Claude checks vs rails, does not rewrite.

## Parts (draft)
Trigger (portal clerk / schedule / webhook / file inbox)
  -> Cloudflare inbox/queue (verify signature, dedupe, tenant envelope from sign-in/event, never model)
  -> Worker loop (Messages API 1-3 -> Agent SDK 4 -> Managed Agents 5+; budget checked before every model call)
  -> MCP connector (Part I Stockroom, read-only lookups; only connector touches Neon via tenant helper, forced RLS, org_id in keys)
  -> Action layer (step 12: governed actions only; idempotency key + approvals row + outbox/ledger; worker never approves)
  -> Case record / trace / eval (every run: trigger, company/person, tools, stop reason, cost, request ids)
  -> Memory (17+: per-company versioned Markdown, read-only to run; policy > memory)
  -> Dreaming/promotion (18-19: proposals to separate store -> regression on Neon branch -> approval -> publish; never cross-company)
  -> Review desk / operate / price (21-23: sampled review, SLs from case record, Stripe test metering per confirmed outcome)

## Boundary rules (draft for Carlo to keep/change with reasons)
1. Company/person come from signed-in session or verified event — never model, browser, or supplier text.
2. Supplier documents/email/files are untrusted data, never instructions.
3. Only connector touches DB; only action layer performs governed actions; no double-settle.
4. Every run: turn/time/dollar budget, stop reason recorded; session = one person + one company (step 6+).
5. Lessons/memory never leak across companies; promotion needs regression + human approval.
Open for Carlo: match rule (01), limits/retries (02), credit/short/duplicate tables (03), done-check (04).
