# LLM migration progress

Date: 2026-10-19 (Asia/Kolkata)

## Phase 0 — safety net and audit

- **Complete.** Created tag `pre-llm-migration` and branch `llm-migration` from
  the existing `chat-page` HEAD (`77f209c`).
- Baseline `pytest -q` initially stopped during collection at the pre-existing
  indentation error in `ai_engine/services/assistant.py:381`. See
  [BASELINE.md](BASELINE.md).
- Direct generation, embedding, safety, Life Map, config, and deployment
  assumptions are recorded in [AUDIT.md](AUDIT.md).
- Official OpenAI SIWC pages were fetched and used as the contract; differences
  from the initial request are in [DECISIONS.md](DECISIONS.md).

## Phase 1 — provider layer and OAuth

- **Complete.** Added `ai_engine/llm/` with async interface, streaming,
  non-streaming calls, cancellation, circuit breakers, fallback chain, fake and
  lazy Ollama providers, OpenAI-compatible provider, LangChain adapter, PII
  minimization, protected token storage, OAuth/PKCE, model catalog, refresh,
  revoke, and FastAPI routes.

## Phase 2 — call-site migration and UI

- **Complete.** The active Streamlit Chat page now adapts the existing
  synchronous worker to `LLMClient`; OAuth tokens are no longer passed to the
  legacy chat-completions transport. RAG/legacy assistant calls use the same
  provider layer. Chroma's existing HuggingFace embeddings are unchanged.
- Settings and the Video Chat More panel expose cloud consent, ChatGPT connect/
  disconnect, usage management, fallback order, and server-side API-key entry.
- Life Map extraction is inert by default, cloud-consent gated, and can use
  local Ollama only through an explicit opt-in.

## Phase 3 — verification and handoff

- **Complete for repository checks; live-account verification remains partial.**
- Mock OAuth/Responses streaming, fallback-on-limit, provider-switch, token
  redaction, compact async interface, and Streamlit settings checks are
  present and passing.
- Full suite result after migration: **218 passed, 4 warnings** with
  `pytest -q` (the added mock integration/settings tests are included).
- Streamlit smoke check returned HTTP 200 on loopback port 8512 (an earlier
  check also passed on 8511).
- Real ChatGPT OAuth still requires the human one-time browser sign-in; no live
  token or account was used in this worker.
