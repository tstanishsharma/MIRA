# Chat change log

## Voice, send and reply latency repair

- Background cancellable STT, automatic one-time send after recording submission and no second transcript Send. Current permission/stamp checked before upload and delivery; attachment notices still gate generation, unknown ASR confidence cannot qualify Twin learning.
- Credential-free keepalive pools and a persistent async loop; explicit models bypass catalog lookup. Keep Luna/none, shorten the first sentence and retain one sentence-level output Governor rather than double buffering. Failed raw fragments cannot splice into fallback output.
- Move Twin prep off the send-paint path; skip cold RAG for long narration; poll active work at 100 ms and expose per-stage numeric timings.
- Extended the deterministic output guard after a new test found a pre-existing medication-change instruction gap.
- Verified 380 Python tests, 41 targeted tests, 20 Chat browser checks, 19 Video browser regressions, 4 read-only actual-production Chat checks and compileall. Source-only archive: `_archive/chat-before-fast-voice-send/source.zip`.
- Warm real synthetic ASR 234–239 ms; first safe answer from server-received audio 2.58–2.64 s. Remaining Luna first-token wait ~2.1 s is disclosed; no sub-second guarantee. Full evidence, initial slower run and physical-device limits: [LATENCY.md](LATENCY.md).

## 2026-10-20 — sidebar and composer follow-ups

- Matched Video Chat's navigation widths (190px standard, 205px wide, 160px compact, 62px tablet icon rail), row heights, spacing and wordmark size. Fixed the shell width/position and removed resizing. Encouragement stays in flow, with an internal sidebar scroll on very short windows rather than covering Settings.
- Accounted for Streamlit's extra wrapper, reserved scrollbar gutters and negative Markdown margins. Explicitly bounded the remaining main width and let Notes shrink/scroll on short desktop windows.
- Removed the native nested input border and rectangular text-area outline. Focus uses one outer composer border; keyboard focus indicators remain on buttons.
- The three suggestions are now conversation starters only: hidden once history contains a user message, including restored chats, completed/stopped streams and errors/retries. A deliberate New conversation brings them back.
- Verification: 36 focused Python tests passed; the browser runner passed eight viewport checks plus short-window scrolling, focus/keyboard checks and conversation interactions using isolated fake providers. Screenshots: `screenshots/verified-composer-focus.png` and `screenshots/verified-conversation-started.png`. Output: `composer-browser-test-output.txt`.

## 2026-10-20 — layout and connection repair

- Preserved the incoming, already-dirty working tree; did not reset branches or overwrite existing tags. Replaced-source backups are in `_archive/chat-layout-before-fix/` (`app.py`, `chat_page.py`, `ui_theme.py`, `credential_storage.py`, `rag_pipeline.py`). No credentials were archived.
- Replaced disconnected HTML fences with keyed Streamlit containers and `ai_engine/assets/chat.css`. Notes, empty state and footer now share a complete card.
- Bundled Inter and its license, removed the Chat route's external font request, and added loopback/light/static-upload configuration in `.streamlit/config.toml`.
- Removed the top-right gear/avatar per the user's follow-up; increased card height by 64px without extending beyond the viewport. Tablet/phone notes use a dialog.
- Integrated the paperclip, microphone and send input; added an actual upstream Stop button, safe sentence repainting, acknowledgement before attachment send, transcript review, Retry correction, note error reporting, and opted-in history restore/reset.
- Unified Settings/Chat OAuth clients and consent. Fixed Windows readable-but-unwritable keyring split-brain: established encrypted fallback accounts are discovered after restart; explicit logout cannot resurrect an old credential.
- Verified the user's existing protected account is recognized (`connected=true`, `plan_access=true`), the real Chat badge reads `Private · Cloud AI`, and the Connect notification is absent. No real model reply was requested for this check.
- Added `tests/test_credential_store_restart.py`, isolated account fixtures, and the reproducible browser runner `scripts/verify_chat_ui.py`. All browser interaction data goes to a throwaway directory, never the user's notes/consent.
- Optional RAG now requires cached embedding weights and disables Chroma telemetry rather than fetching models during a chat turn.

## 2026-10-19

- Preserved the pre-change repository state at tag `pre-chat-page` and started branch `chat-page`.
- Added the dependency-light provider/safety/orchestration core in `ai_engine/chat/` and its focused unit tests.
- Began replacing the broken legacy text-provider boundary with the existing provider-neutral LLM layer.
- Replaced the broken legacy assistant/RAG boundary, removed unsupported local-provider adapters/dependencies/docs, and kept the pre-change state recoverable through tag `pre-chat-page`.
- Removed the unused dataset exploration notebook from the working tree; it was not part of the runtime app and its old provider examples conflicted with the provider contract.
