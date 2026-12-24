# Ollama and generation audit

Date: 2026-10-19.

## Pre-migration generation sites

- `ai_engine/rag_pipeline.py` previously imported `langchain_ollama.OllamaLLM`,
  probed `/api/generate`, selected `phi3:3.8b`/small alternatives, and called
  `llm.invoke()` for greeting and RAG prompts. Options were temperature `0.6`
  and `num_predict=240`; no production streaming, `num_ctx`, or `keep_alive`
  was present.
- `ai_engine/life_map/extractor.py` previously had a raw local extraction
  adapter with `phi3:3.8b`, `/api/generate`, temperature `0`, and
  `num_predict=500`. Evidence substring validation and crisis bypass were
  local and are preserved.
- `ai_engine/services/assistant.py` contained raw OpenAI-compatible/Ollama
  HTTP compatibility code plus an offline reply. Its stable `ask()` result
  contract is preserved, but active generation now uses `ai_engine.llm`.
- `ai_engine/dataset_exploration.ipynb` retains an exploratory Ollama example;
  it is not an application call site.

## Embeddings and local classifiers

- `rag_pipeline.py` and `vector_store.py` use HuggingFace
  `all-MiniLM-L6-v2` embeddings with Chroma. No Ollama embedding function was
  found, so existing collections remain valid and are not re-embedded.
- Mood, intent/understanding, Twin state, Thompson sampling, response
  validation, and crisis detection are local heuristics/state code.
- `personalization/safety.py` is deterministic regex detection plus a fixed
  verified-resource reply. It never depends on a network model.
- No separate Ollama classifier or session summarizer was found.

## Config/deployment assumptions

- Old `.env.example`, README, and deployment comments named `phi3:3.8b` and
  required a running Ollama process.
- `requirements.txt` used to include the Ollama LangChain integration.
- Docker did not start Ollama but expected it on the host through
  `host.docker.internal`.
- `rag_bench` documents Ollama as an optional full-pipeline adapter; its dummy
  and retrieval tests do not import it.

## Migration boundary

Only text generation moved to the provider layer. HuggingFace embeddings,
Chroma data, local Twin state, and deterministic safety behavior remain local.
Ollama is now a lazy optional legacy provider and is not required for startup.
