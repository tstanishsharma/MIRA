# Video Chat: Groq-only speech recognition

> Historical Groq-only migration evidence. STT remains Groq-only, but the old
> separate provider switches, local-reply policy, missing-key status and benchmark
> instructions below are superseded. Current setup, Luna/none, Start acknowledgement
> and speaker-loop prevention: [ECHO_PROTECTION.md](ECHO_PROTECTION.md) and
> [PROGRESS.md](PROGRESS.md).

## Current behavior

The latest user request removes the earlier local Whisper path and fallback.
Video Chat now uses **Groq `whisper-large-v3` only** for speech-to-text. This
supersedes the original all-local design and intermediate Groq-preferred/local-
fallback design. Historical baseline screenshots and `BENCHMARK.json` describe
the earlier pipeline, not current Groq performance.

- No local Whisper construction, model loading, partial transcription jobs or
  provider fallback in the active Video pipeline.
- Removed `models/video-chat/whisper-tiny/`: four downloaded artifacts totaling
  **78,203,619 bytes** (~74.6 MiB). Updated the ignored download manifest.
  See `GROQ_ONLY_MODEL_REMOVAL.json`.
- `scripts/setup_video_chat.py --download` no longer offers `--whisper` or
  downloads speech-recognition weights. Piper, MediaPipe and optional Ollama
  setup remain. Those installed models and all personal data/credentials were
  retained.
- The inactive legacy Video service also no longer constructs a local speech
  adapter. The optional shared local adapter/dependency used by **Chat
  dictation** remains for compatibility; Video does not call it.
- Camera estimates, local Ollama/support replies and Piper/device-local TTS
  are unchanged. Chat's saved OAuth and Luna/none preferences are unchanged.

## Configure Groq securely

1. Create a Groq API key at <https://console.groq.com/keys>.
2. In **Settings → Voice & video → Groq speech-to-text**, save it in the
   password-only field. Do not put keys in conversation text, logs or commits.
3. Press **Test Groq connection**. The explicit test sends an authenticated
   **GET `/openai/v1/models`**, checks the configured speech model is listed,
   and sends **no audio**. Opening Settings never makes this request. A passing
   check establishes key/model access, not future quota, accuracy or latency.
4. Start a new Video Chat session and separately enable **Microphone** and
   **Send speech to Groq**. Camera preview and facial-cue analysis remain
   independent choices. Raw-media saving is not offered.

Alternatively configure `GROQ_API_KEY` in the ignored `ai_engine/.env` and
restart MindMate. **The environment key takes precedence over the saved key.**
Settings warns when a newly saved key is shadowed. Removing a saved key does
not remove an environment key. ChatGPT OAuth is not Groq authentication.

Video configuration:

| Variable | Meaning | Default |
| --- | --- | --- |
| `GROQ_API_KEY` | Server-only environment key, otherwise protected store | unset |
| `MINDMATE_VIDEO_GROQ_MODEL` | Video transcription model | `whisper-large-v3` |
| `MINDMATE_VIDEO_GROQ_TIMEOUT` | Request timeout, clamped to 1–20 seconds | 15 |
| `MINDMATE_VIDEO_LANGUAGE` | Optional ISO language hint; empty auto-detects | empty |

`GROQ_STT_MODEL` remains Chat-only. Retired
`MINDMATE_VIDEO_STT_PROVIDER` values and local Whisper model paths no longer
control Video Chat. Even a stale `...STT_PROVIDER=local` cannot select a local
backend. Direct construction with `VideoConfig(stt_provider='local')` fails.

## Upload and failure handling

`audio.py:ConsentSpeechRouter` encodes one completed, bounded utterance as a
mono, 16 kHz, PCM16 WAV in memory and calls the shared
`chat/stt.py:GroqWhisperAdapter` with `verbose_json`. Language auto-detection is
the default. Confidence comes only from actual returned segment logprobs;
unknown confidence stays `None` and cannot qualify for Twin learning. All-silent
segments/empty text do not create a user turn.

Microphone capture requires a configured key and both voice consents. Without
these, the choice dialog explains setup or asks the user to uncheck Microphone
for text-only mode. The server also rejects/bypasses unconsented audio; browser
checks are not the security boundary.

Consent is checked before adapter work, immediately before HTTP upload and
before accepting the result. A captured turn ID and capture revision invalidate
queued work across interrupt, mute/unmute and revoke/re-enable races. In-flight uploads cannot be
unsent, but their results are discarded after revocation/disconnection/end.
There are no automatic audio retries, local fallbacks or repeated partial uploads.

| Condition | Safe error / next step |
| --- | --- |
| Missing key | `GROQ_KEY_MISSING`: add a key in Settings and test it |
| HTTP 401 | `GROQ_AUTH`: replace invalid/expired key; check environment override |
| HTTP 403 | `GROQ_FORBIDDEN`: inspect account permissions, region and network |
| HTTP 429 | `GROQ_RATE_LIMIT`: wait and check quota before retrying |
| HTTP 400/404/413/422 | `GROQ_REQUEST`: check model and try shorter audio |
| Network/timeout | `GROQ_NETWORK`: check connectivity and retry deliberately |
| Provider/server error | `GROQ_UNAVAILABLE`: retry later or use text |
| Malformed response | `GROQ_RESPONSE`: retry or use text |
| Consent revoked | `GROQ_CONSENT_REQUIRED`: no returned transcript is used |
| No clear speech | `NO_SPEECH`: speak again or type |

Groq failures are no longer collapsed into a generic unavailable message or
hidden by local transcription. The adapter sends an explicit MindMate HTTP
User-Agent, closes responses on success/error, restricts endpoints/redirects to
HTTPS `api.groq.com`, and disables environment proxies. Provider response
bodies, request headers and exception text are never shown/logged. On Groq
errors, the browser mutes/releases microphone capture; text, captions and End
remain usable. After fixing the cause, unmute deliberately or start a new call.
Pending device startup is invalidated so it cannot reactivate capture after a
Groq error, revocation or End.

## Privacy and persistence

The API key never goes to browser JavaScript. Only consenting voice utterances
leave the device for Groq; its terms and retention policy apply. MindMate does
not persist raw audio/WAV/PCM. Existing explicit transcript and reviewed
Journal/Twin-summary choices are separate and unchanged. Crisis detection and
resources remain local after transcription, and a crisis latch continues to
suppress generation, visual estimates and Twin writes.

Source-only pre-change archive:
`_archive/video-before-groq-only/source.zip`. It contains no keys, databases,
personal messages, recordings or model weights.

## Verification and limits

- **331 Python tests passed**, four existing dependency deprecation warnings:
  `groq-only-python-tests.txt`.
- Model-free tests cover the exact multipart model/format/WAV, auto language,
  reported/unknown confidence, missing key, 401/403/429/request/server/network
  failures, no retry or fallback, revoked and queued/re-enabled consent, no
  history/LLM after STT failure, explicit Settings test, endpoint/redirect
  restrictions and setup without Whisper downloads.
- **14 browser checks passed**: `groq-only-browser-tests.txt` /
  `UI_VERIFICATION.json` cover synthetic adapters/media only: responsive UI, missing-key/text-only behavior, required
  separate consent, capture/reconnect/revoke/End, interruption, synthetic Groq
  error capture release, summaries, crisis and denied-device paths. No live
  Groq HTTP or physical devices are exercised by this runner.
- **4 production checks passed**: `GROQ_ONLY_PRODUCTION_VERIFICATION.json`,
  fresh production route/UI,
  **read-only** (no session start, device access, upload, consent change or
  summary write). **7 read-only Settings regression checks passed** in
  `../settings/groq-only-browser-tests.txt`.
- **No Groq key is configured in this installation at verification time.**
  Successful real Groq transcription, its quality and its latency remain
  **unverified**, not claimed fixed by fake responses. Physical microphone,
  speaker/echo and human-face validity still require a human test.

Reproduce:

```bash
python -m pytest -q
python scripts/verify_video_chat_ui.py
python scripts/verify_settings_ui.py
python scripts/verify_video_groq_production.py
python -m compileall -q ai_engine scripts tests
node --check ai_engine/video_chat/web/app.js
```

The optional benchmark now requires **both** `--live --allow-groq` and a key;
it explicitly uploads synthetic Piper speech (API usage/terms apply):

```bash
python scripts/benchmark_video_chat.py --live --allow-groq --runs 3
```

It writes `GROQ_BENCHMARK.json` separately and does not overwrite the historical
local-only benchmark. Server first-audio production is not physical speaker
playback latency.
