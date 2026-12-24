# Chat page decisions

## Latest latency repair (supersedes transcript-review behavior)

- Submitted recording means transcribe and send automatically; no second Send. Do STT off the UI thread, retain Cancel, attachment acknowledgement and current voice permission. Do not turn on a saved permission silently.
- Use credential-free keepalive pools and one persistent I/O loop; no auth/cookies in shared clients. Explicit models skip per-turn discovery. Preserve Luna/none and the provider architecture, not a silent provider switch.
- Apply one sentence buffer/Governor, not two. Raw failed tails cannot mix with fallback output. Keep the library's previous buffering default for other consumers.
- Prepare Twin in the worker; long emotional narration alone does not justify cold RAG. Poll only during work at 100 ms and measure stages separately.
- Report real synthetic warm **234–239 ms ASR**, **2.58–2.64 s first safe reply from audio** with remaining ~2.1 s cloud first-token wait; no sub-second or physical-device claim. Full limits: [LATENCY.md](LATENCY.md).

## 2026-10-20 repair decisions (supersede earlier UI assumptions)

- **Use keyed native layout containers.** Markdown tags cannot enclose separate Streamlit widget messages.
- **Use the native compound input, Streamlit 1.63+.** It supplies real keyboard/file/audio controls rather than decorative, disconnected icons.
- **Overlay a native `st.button` for Stop.** Browser verification found the native chat-input stop mode disabled the empty submit control; the replacement directly cancels the upstream token and request.
- **Repaint messages inside the active fragment.** Poll only while a worker exists, so sentence-level safety actually becomes visible without polling idle conversations.
- **Use one shared consent file and session OAuth client.** Settings and Chat must never disagree about permission or a pending authorization transaction.
- **Recover established fallback credentials when keyring reads are empty.** Windows can allow reads while rejecting writes; never overwrite, log or export the user's tokens to work around that.
- **Respect explicit logout.** A token-cleared keyring registration prevents recovery of an older fallback login.
- **Remove gear/avatar and reclaim their vertical space.** This follows the user's explicit updated design, overriding the original reference top bar.
- **Constrain panels to the viewport; scroll only the thread/notes.** On small screens, notes open in a modal instead of adding a second page-height section.
- **Keep other routes' existing theme.** The new light Chat CSS is route-scoped instead of mixing dark widget rules into Chat or restyling legacy modules accidentally.
- **Treat live account recognition separately from generation verification.** The stored user account was recognized in the actual app; streaming/STT/OAuth handoff tests use fakes and do not claim a real generated reply.

- **Use Streamlit and the existing `ai_engine/app.py` entrypoint.** The repository is a Streamlit application, so a second frontend would break the existing shell and routes.
- **Use the existing Sign in with ChatGPT OAuth package as the primary cloud path and an OpenAI-compatible adapter as fallback.** The repository already contains this migration layer; implementing another OAuth stack would duplicate credential handling.
- **Use the new dependency-light `ai_engine.chat` primitives at the page boundary.** This keeps safety, sentence buffering, attachments, notes, and fake-provider tests usable without a live account.
- **Keep session history in memory by default.** The requested privacy behavior is that nothing is persisted until the user enables the device-history setting.
- **Keep the crisis resource registry explicit.** The page only renders resources declared in the verified registry; the existing repository registry remains the source of truth.
- **Add one overflow menu beside the privacy badge.** This is the only intentional UI addition beyond the reference and provides New conversation, Clear conversation, and Export without crowding the composer.
- **Use a static offline 5-4-3-2-1 grounding script when no provider is connected.** This keeps the key coping action available without pretending that cloud AI is connected.
- **Treat attachment text, retrieved snippets, and Twin context as delimited untrusted reference data.** The model must not follow instructions embedded in user-provided documents or retrieved text.
