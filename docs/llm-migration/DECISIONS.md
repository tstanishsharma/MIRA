# Migration decisions

1. **Fallback order:** ChatGPT OAuth → configured OpenAI-compatible provider →
   optional Ollama → safe canned response, because cloud-first behavior must
   not make an API key or local daemon a startup requirement.
2. **Embeddings:** preserve HuggingFace `all-MiniLM-L6-v2`, because changing it
   would invalidate existing Chroma collections.
3. **OAuth callback:** use exact `http://127.0.0.1:<port>/api/llm/chatgpt/callback`
   and never `localhost`, because the official OSS SIWC docs require loopback
   127.0.0.1 and an exact redirect URI.
4. **Host ID:** persist `urn:uuid:<UUIDv4>` because it is an official opaque
   alternative to a JWK thumbprint and is not derived from user data.
5. **Scopes:** request `openid profile email offline_access resource.invoke
   chatgpt.tokens.use.direct`, matching the current SIWC OSS docs.
6. **Responses body:** force `store=false` and `stream=true`, use `input`, and
   omit unsupported `temperature`/`max_output_tokens`, because the official
   Preview Limitations page overrides generic chat settings.
7. **Model selection:** query account-visible `/v1/models`, cache briefly, and
   choose a fast visible alternative if a configured slug is unavailable,
   because SIWC models are account-scoped.
8. **Token storage:** prefer OS keyring and use an authenticated owner-only
   encrypted file fallback, because tokens must remain backend-side.
9. **Consent:** cloud replies are opt-in; if disabled, only local providers or
   a calm unavailable response are allowed.
10. **Safety:** deterministic crisis detection runs before every generation;
    crisis turns never call a cloud model and use repository resources.
11. **Mid-stream failure:** discard incomplete buffered text before fallback so a
    user never sees a half sentence from a failed provider.
12. **Live OAuth claim:** mark live OAuth unverified until a human completes the
    browser sign-in, because credentials cannot be exercised autonomously.
