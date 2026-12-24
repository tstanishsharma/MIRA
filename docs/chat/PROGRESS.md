# Chat page progress

## Latest voice/send/reply latency repair

Implemented asynchronous STT and automatic send after recording submission,
credential-free pooled HTTP and persistent I/O, one safety sentence buffer,
explicit-model catalog bypass, short opening sentence, worker-owned Twin prep,
selective RAG and 100 ms active polling. Voice permission stays user-controlled;
cancelled/changed-consent results and unknown-confidence Twin learning are blocked.

Verified **380 Python tests**, **41 targeted Chat tests**, **20 Chat browser
checks**, **19 Video browser regressions**, compileall and a healthy restarted
production app. Four additional read-only actual-production Chat checks verified
the saved account/composer without media access or consent/history byte changes.

Real synthetic warm ASR **234–239 ms**; audio→first guarded reply **2.58–2.64 s**.
Remaining Luna first-token wait ~**2.1 s**; not sub-second, not physical-device
verification. Initial slower loaded-machine results remain preserved.

Current report/evidence: [LATENCY.md](LATENCY.md), [REPAIR_REPORT.md](REPAIR_REPORT.md).
The older checklist below is historical, including its old test counts, review
workflow and then-unverified live-provider status.

## 2026-10-20 layout repair — historical status

The earlier phase checklist below is historical and overstated visual verification. It is superseded by this repair record and `UI_COMPARISON.md`.

- [x] Preserved incoming work; source backups in `_archive/chat-layout-before-fix/`, no credentials copied.
- [x] Repaired real keyed layout, complete notes card, self-hosted Inter, compact compound composer and viewport bounds.
- [x] Removed the top-right gear/avatar per the user and modestly increased panel height; desktop/tablet/phone composer stays inside one window.
- [x] Real browser interaction verification: streaming visible before completion, upstream Stop, notes CRUD, error Retry, attachments with notice, fake microphone/STT review, mock OAuth handoff, offline grounding/crisis bypass, no unexpected browser hosts or JS errors.
- [x] Verified reference fixture at 1672×941, wide 1917×907, tablet 1100×900, phone 390×844. Screenshots and `UI_VERIFICATION.json` are present.
- [x] Found and fixed the actual saved-login failure: Windows keyring was empty/readable while signed-in tokens existed in the encrypted fallback. New clients now discover that established fallback without reviving deliberately logged-out accounts.
- [x] Verified the existing user's saved account after restart: connected + plan access, actual Chat badge `Private · Cloud AI`, no Connect notification. No account/token details were printed.
- [x] Full Python suite: **223 passed, 4 existing warnings**; syntax compilation succeeds. Evidence: `final-python-tests.txt`.
- [ ] Live cloud-generated reply and hosted Groq transcription were not exercised; interaction tests use fakes. Account recognition is verified, not a claim about a live generated reply.
- [ ] Automatic VAD, exact pixel equality, and a repository-wide deletion of historical provider references are not claimed. See `REPAIR_REPORT.md` for boundaries.


## Phase 0 — safety net and inspection

- [x] Preserved the current repository state with tag `pre-chat-page`.
- [x] Created and switched to branch `chat-page`.
- [x] Recorded the pre-existing compile/pytest collection failure in `BASELINE.md`.
- [x] Inspected the Streamlit shell, RAG/retrieval helpers, Safety Governor, Twin/personalization, Video Chat/STT, storage, and the existing LLM migration package.
- [x] Added the provider-neutral chat core under `ai_engine/chat/` with focused tests (`10 passed`).
- [x] Repaired the legacy assistant/RAG import boundary and removed old local-provider references from the working tree.
- [x] Removed the obsolete legacy provider/API/configuration paths and updated the provider docs; on-device Whisper remains only as an explicitly configured speech-to-text fallback.

## Phase 1 — implementation

- [x] Integrated the chat page into the existing Streamlit route.
- [x] Added truthful provider/consent states, attachments, dictation fallback, notes, crisis latch, and responsive styling.
- [x] Preserved Video Chat and existing non-chat pages.
- [x] Added cancellable background streaming with a visible Stop control, browser clipboard copy, Enter-to-send/Shift+Enter handling, and a loopback OAuth callback listener.
- [x] Completed a repository keyword scan for retired provider names; no runtime, configuration, or documentation references remain.

## Phase 2 — verification

- [x] Added and ran unit/integration coverage for chat behavior.
- [x] Ran the full existing suite: `216 passed, 4 warnings`.
- [x] Rendered the reference fixture with Streamlit AppTest at the requested content/state; the built-in browser websocket could not be persisted in this worker (see `UI_COMPARISON.md`).
- [x] Reviewed error, streaming, not-connected, and crisis states through deterministic tests and fixture paths.
