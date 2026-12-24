# Provider migration notes

MindMate's generation boundary is provider-neutral. The supported adapters are
Sign in with ChatGPT OAuth, an explicitly configured OpenAI-compatible endpoint,
and a deterministic fake provider for tests. Input consent, payload
minimization, sentence-level output safety, cancellation, and safe fallback are
implemented in `ai_engine/llm/` and `ai_engine/chat/`.

No provider is contacted without explicit consent and a configured connection.
The fake provider keeps unit and integration tests credential-free.
