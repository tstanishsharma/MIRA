# LLM migration changelog

## 2026-10-19

- Created `pre-llm-migration` and `llm-migration`.
- Recorded the baseline collection error and Ollama/generation audit.
- Added the async provider package, fallback/circuit/cancellation behavior,
  LangChain adapter, payload minimization, OAuth/PKCE, protected storage, and
  FastAPI connection routes.
- Migrated active Streamlit Chat, RAG/legacy assistant, and Life Map provider
  paths to the shared provider boundary.
- Added cloud consent, ChatGPT connect/disconnect/usage UI, API-key storage, and
  local-only attachment handling.
- Updated README, env example, Docker/entrypoint notes, and migration docs.
