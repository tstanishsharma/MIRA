# LLM migration privacy contract

When **Use a cloud AI provider for replies** is enabled, MindMate may send the
current text, a short rolling history, a few bounded retrieved snippets, and a
minimal personalization summary to the selected provider. Common email, phone,
card, SSN, IP, and obvious API-key patterns are scrubbed where feasible.

Raw Twin logs, camera frames, audio, video, arbitrary IDs, and attachment text
are not sent by the migrated provider path. Voice transcription remains a
separate explicit consent flow. The deterministic Safety Governor runs locally
before and after generation; crisis turns bypass all network models and use the
verified local resource registry.

OAuth access, refresh, and ID tokens remain backend-only in the OS keyring or an
encrypted owner-only fallback. They never enter browser JavaScript, cookies,
URLs, logs, or API responses. Disconnect clears local tokens and attempts
remote refresh-token revocation.

The ChatGPT plan flow uses `store=false` and streaming Responses requests. Plan
limits are shared across eligible apps; MindMate links to ChatGPT Usage
settings. The tests verify this contract with mock OAuth/model transports. A
real account still requires the human one-time browser sign-in.
