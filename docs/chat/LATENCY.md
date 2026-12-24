# Chat latency investigation and repair

## What was actually slow

The regular Streamlit Chat path is distinct from the continuous Video call.
Inspection found app-side delays beyond Groq inference:

1. Native recording submission synchronously transcribed audio in Streamlit,
   reran the app, filled a review draft and required **another Send**.
2. Shared Chat STT opened a new urllib connection each time. Chat's async bridge
   also created/closed an event loop per reply, preventing pooled async reuse.
3. LLMClient buffered complete sentences, then ChatOrchestrator buffered them
   again. The first buffer could remove the trailing separator, causing the
   second buffer to wait for the **next completed sentence**.
4. Explicit configured OAuth models still entered model-catalog selection.
5. Twin preparation could run synchronously before the sent message repainted.
6. Ordinary long emotional check-ins could start cold RAG merely for being long.
7. The UI polled reply output every 200 ms and did not separate raw first-token,
   safety-ready and render latency in diagnostics.

## Changes

- Submit recording now means transcribe **and send once automatically**. STT runs
  in a cancellable worker; the composer shows progress and Cancel instead of
  blocking. Pending attachments still require acknowledgement before generation.
- Reuse credential-free Groq/LLM connection pools and one long-lived Chat I/O
  loop. Credentials are passed per request; cookies, redirects, environment
  proxies and upload retries are disabled. Resolve the current Groq key each turn.
- Chat requests raw provider chunks from LLMClient and retains **one complete-
  sentence buffer plus the output Governor** in ChatOrchestrator. Other LLMClient
  callers retain the previous buffering default. A failed raw stream is not
  spliced into another provider's answer; incomplete text is discarded.
- Use the explicit configured model directly, with discovery only if no model
  is configured. The current account remains `gpt-6-luna`, reasoning `none`.
- Request a short opening sentence and 2–3 concise sentences unless detail is
  explicitly requested. Unsupported Responses token/temperature fields remain omitted.
- Move eligible Twin preparation into the worker, off the sent-message paint
  path. Record its duration rather than assuming it is free.
- Skip cold RAG for long emotional narration; explicit technique/help queries
  can still use bounded retrieval (400 ms, four snippets of 600 characters).
- Poll active transcription/replies at 100 ms; idle conversations do not poll.
- `?nav=chat&debug=1` records numeric send→worker, STT, raw provider first-token,
  safe-sentence-ready, render-wait and completion timings, model/effort and fallback.

## Permission and safety boundaries

The actual saved **Chat Groq voice permission was off** during inspection. It
was not silently enabled. Turn on **Send my voice to Groq for transcription**
in Settings → Privacy & consent to use online Chat dictation. This is separate
from Video's Start acknowledgement. Merely opening Chat contacts no provider.

Before an upload and before accepting its result, the worker checks current
voice permission/cancellation and the captured consent timestamp. Revoking then
re-enabling cannot resurrect an old recording. Already-sent uploads cannot be
unsent. Cancelled/late results never send or generate replies. Raw audio is only
held in memory and released after this request; it is not recorded to disk.

Unknown/low ASR confidence is not invented and does not qualify Twin preparation
or learning. Uncertain wording asks the model to clarify. Crisis detection,
verified contacts and output checks stay local. Testing also found and closed a
pre-existing medication-change instruction gap in the deterministic output guard.

## Live synthetic measurements

Explicit synthetic speech was generated in memory and intentionally sent to Groq
and the saved OAuth account. No personal messages/history, transcripts, replies,
credentials or media were logged. These include the STT HTTP request and real
Chat bridge/orchestrator safety path, **not** browser upload/rerun, recording
controls, physical microphone quality or speaker timing. Retrieval and Twin were
not exercised in these synthetic live requests. Small samples, not an SLA.

| Run | STT HTTP | First safe reply after text | Audio received → first safe reply | Completion |
|---|---:|---:|---:|---:|
| Before, cold | 496.24 ms | 4718.21 ms | 5214.45 ms | 5389.86 ms |
| Before, warm | 356.62 ms | 2952.74 ms | 3309.36 ms | 3593.37 ms |
| After, cold | 659.38 ms | 2830.12 ms | 3489.50 ms | 3489.53 ms |
| After, warm 1 | 234.33 ms | 2401.42 ms | 2635.75 ms | 3040.08 ms |
| After, warm 2 | 239.29 ms | 2342.26 ms | 2581.55 ms | 2995.92 ms |

All rows completed with `whisper-large-v3-turbo` → `gpt-6-luna` / `none`,
**no fallback**. The first Luna token in the last two runs still took
**2089.49 / 2138.31 ms**. This is the dominant remaining wait; millisecond Groq
transcription does not imply millisecond AI answers. No sub-second reply claim.

Evidence: `FAST_CHAT_BEFORE.json`, `FAST_CHAT_AFTER.json`,
`fast-chat-before.txt`, `fast-chat-after.txt`.
An initial after-run performed alongside browser startup was slower (STT
1155.06 / 356.39 ms; first safe replies from audio 4644.47 / 3093.57 ms).
It is preserved as `FAST_CHAT_AFTER_INITIAL.json` / `fast-chat-after-initial.txt`,
not hidden or presented as uniformly faster cold performance.

Local synthetic browser submission→visible user bubble measured
**214.1 / 228.0 / 237.9 ms** (`UI_VERIFICATION.json`). This measures the real
Streamlit UI with fake providers, **not live-provider end-to-end latency**.

## Verification and reproduction

- **380 Python tests passed**, four existing dependency warnings:
  `fast-chat-python-tests.txt`. Targeted Chat suite: **41 passed**.
- **20 Chat browser checks passed**: `fast-chat-browser-tests.txt`, including
  asynchronous STT, one automatic send, responsive cancellation with ignored late
  results, guarded streaming, Stop, Retry, attachments, crisis and responsive UI.
- **19 Video browser regression checks passed**:
  `../video-chat/chat-speed-regression-browser-tests.txt`; speaker-loop protection
  remains intact. No physical acoustic claim.
- **4 read-only actual-production Chat checks passed**: saved cloud account and
  composer render, no media/provider requests, no consent/history byte changes
  (`FAST_CHAT_PRODUCTION_CHECK.json`, `fast-chat-production-check.txt`).
- Compileall passed. Production Streamlit restarted; health `ok`.

Explicit new live test (uses Groq upload and plan allowance):

```bash
.venv/Scripts/python.exe scripts/benchmark_chat_latency.py --live --allow-groq --allow-luna --mode after --runs 2
```

The benchmark uses independent synthetic-test permission and never changes the
real user's saved voice/cloud consent. It rejects fallback as a successful timing.
Source-only safety net: `_archive/chat-before-fast-voice-send/source.zip`.
