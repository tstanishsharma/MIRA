# MindMate

MindMate is a Streamlit-based supportive wellbeing companion. The main Chat
page is a calm, light glass UI for reflecting, using small grounding exercises,
and optionally asking a connected AI provider for a concise reply. It is not a
therapist, diagnosis tool, crisis service, or replacement for professional care.

## Video Chat — automatic voice with echo protection

Video Chat automatically submits recognized speech and plays short spoken
replies. It uses **Groq `whisper-large-v3`** for transcription and the saved
ChatGPT connection with **GPT-6 Luna / reasoning effort `none`** for replies.
There is no local Whisper fallback. Speech output and camera analysis stay local;
missing cloud access produces an actionable error or labelled local support.

1. Open **Settings → Voice & video → Groq speech-to-text**.
2. Save a Groq API key from <https://console.groq.com/keys> in the password field.
   ChatGPT sign-in does **not** provide Groq access. Alternatively set
   `GROQ_API_KEY` in your ignored `ai_engine/.env` and restart the app; an
   environment key takes precedence over a saved key.
3. Press **Test Groq connection**. This explicitly checks key/model access
   without uploading audio. Merely opening Settings does not contact Groq.
4. Connect ChatGPT in **Settings → AI & connections** for generated replies.
5. Open **Video Chat**, enable **Microphone** if wanted, and press **Start session**.
   The short dialog discloses online processing; speech recognition and AI replies
   are included on Start without additional provider switches. Merely opening
   the page never starts capture or inference. Camera, facial cues and saving
   remain separate choices. With Microphone off, type instead.

**Echo protection:** the microphone track and audio uploads pause during assistant
playback, including gaps between sentences, and resume automatically after a
600 ms echo-clear delay. The server also rejects playback/tail audio before VAD
or transcription. Click **Talk now** on the microphone control to interrupt a
reply; speaking over the assistant is deliberately not treated as a new turn.
Both Piper and device-local browser voices use the same protection.

The key stays server-side in the existing keyring/encrypted store. Only opted-in
utterances are uploaded as in-memory mono 16 kHz WAV files. MindMate does not
save raw audio; Groq's own terms/retention policy apply. Missing/invalid keys,
permission errors, rate limits and network failures have actionable messages,
not a silent local fallback. Persistent Groq errors pause microphone capture.

The explicit `scripts/setup_video_chat.py --download` command installs only
local Piper/face assets (and optionally Ollama), never Whisper weights.
See [`docs/video-chat/ECHO_PROTECTION.md`](docs/video-chat/ECHO_PROTECTION.md)
for the current pipeline, verification and limitations. The latest live synthetic
benchmark measured **3.56–4.65 s to first server audio**, including endpointing;
sub-second generated voice replies and physical speaker timing are not claimed.

## Chat feature

The integrated **Chat with MindMate** route is available from the sidebar and
keeps the existing Video Chat, Journal/Life Map, Insights, Digital Therapeutic
Twin, Resources, and Settings routes intact.

Included behavior:

- local input safety check and offline crisis response before any provider call;
- sentence-buffered streaming with an output Governor on every sentence;
- Stop/cancellation support in the provider boundary, Retry, Copy, and explicit
  Save to notes actions;
- truthful provider badge: `Private · Cloud AI`, `AI not connected`, or
  `Offline`;
- a compact, viewport-height light chat surface with the notes card intact;
  the top-right gear/avatar controls are removed, as requested; only the message
  thread scrolls, and smaller screens open notes in a dialog;
- local `.txt`, `.md`, and `.pdf` attachment extraction with a 5 MB file cap;
  extracted text is sent only after the attachment notice is acknowledged and
  cloud-AI consent is enabled;
- asynchronous dictation through shared STT: Groq with voice permission and a
  configured key, otherwise only an explicitly configured local Whisper adapter;
  submitting a recording sends recognized words automatically, without a second
  Send; cancellation discards late results and attachments still need acknowledgement;
- local conversation notes CRUD, optional Journal handoff, and a dynamic privacy
  footer;
- consent-gated device history and Twin learning, with crisis-latched
  personalization disabled;
- fixture mode for the reference conversation: `?fixture=reference`;
- non-content debug metrics: `?debug=1`.

The complete implementation notes are in [`docs/chat/`](docs/chat/), including
the architecture, privacy contract, decisions, progress, baseline, and visual
comparison log.

## Setup

### Requirements

- Python 3.10+ (the checked-in worker environment uses Python 3.12);
- a virtual environment;
- the dependencies in `ai_engine/requirements.txt`.

MindMate does not require a separate generation service. The existing
HuggingFace embedding model and Chroma collection remain local.

Install and run:

```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS/Linux
source .venv/bin/activate
pip install -r ai_engine/requirements.txt
streamlit run ai_engine/app.py --server.address 127.0.0.1 --server.port 8501
```

The app is intentionally bound to loopback for local use. The Docker entrypoint
also uses `127.0.0.1`; change the deployment boundary explicitly if a trusted
reverse proxy is used.

## Provider configuration

The primary path is **Sign in with ChatGPT OAuth**, implemented in
`ai_engine/llm/oauth.py` with protected credential storage, PKCE, a loopback
callback, account-visible model discovery, and the official Responses API.
The default fallback order is ChatGPT OAuth, an OpenAI-compatible endpoint,
and a calm safe response. The fake provider is available
for tests.

To connect ChatGPT, open **Settings → AI Provider**, enable **Use a cloud AI
provider for replies**, and press **Continue with ChatGPT**. The browser sign-in
is a one-time human step. MindMate stores OAuth credentials only in the OS
keyring or its encrypted, owner-only fallback file; tokens never enter browser
JavaScript, cookies, URLs, logs, or responses. Plan usage can be reviewed at
[ChatGPT Usage settings](https://chatgpt.com/settings/usage).

| Variable | Purpose | Default |
|---|---|---|
| `LLM_PROVIDER` | Provider selection | `chatgpt_oauth` |
| `LLM_FALLBACKS` | Ordered fallback names | `openai_compatible,fake` |
| `LLM_TIMEOUT` | Provider request timeout (seconds) | `45` |
| `LLM_MAX_TOKENS` | Common output cap | `256` |
| `LLM_TEMPERATURE` | Common temperature (not sent to SIWC Responses) | `0.2` |
| `LLM_CHATGPT_OAUTH_MODEL` | Optional account-visible model slug | library: discovered; this installation: `gpt-6-luna` |
| `LLM_CHATGPT_OAUTH_REASONING_EFFORT` | Optional Responses `reasoning.effort` | this installation: `none` (GPT-6 Luna's lowest supported setting) |
| `OPENAI_BASE_URL` | OpenAI-compatible base URL | `https://api.openai.com/v1` |
| `OPENAI_API_KEY` | Optional compatible-provider key | empty |
| `OPENAI_MODEL` | Compatible-provider model | `gpt-4o-mini` |
| `LLM_OPENAI_COMPATIBLE_BASE_URL` | Explicit compatible base URL | empty |
| `LLM_OPENAI_COMPATIBLE_API_KEY` | Explicit compatible key | empty |
| `LLM_OPENAI_COMPATIBLE_MODEL` | Explicit compatible model | `gpt-4o-mini` |
| `CHATGPT_OAUTH_STORAGE_PATH` | Protected local OAuth credential file | OS config path |
| `CHATGPT_OAUTH_STORAGE_KEY` | Optional deployment-specific storage key | machine/user binding |
| `GROQ_API_KEY` | Optional hosted Whisper transcription key | empty |
| `GROQ_STT_MODEL` | Groq transcription model | `whisper-large-v3-turbo` |
| `MINDMATE_WHISPER_MODEL` | Optional local Whisper model path | empty |
| `MINDMATE_ENABLE_RETRIEVAL` | Enable local vector retrieval | `1` |
| `MINDMATE_LIFE_MAP_PROVIDER` | Life Map extractor (`auto`, `chatgpt_oauth`, `none`) | `auto` |

Do not commit `.env` files, OAuth tokens, provider keys, audio, or message
transcripts.

## Privacy and consent

Before cloud generation, enable **Use a cloud AI provider for replies** in
Settings and connect an account/provider. With that consent, the provider may
receive the current message, a short rolling history, a few small retrieved
snippets, and a minimal personalization summary. Obvious email, phone, card,
SSN, IP, and API-key patterns are scrubbed where feasible. Raw Twin logs,
audio, video, frames, emails, phone numbers, and IDs are not sent as cloud
context. Attachment text is extracted locally and included only after an explicit
attachment notice and cloud consent; original files are not stored.

With voice consent enabled, the selected recording is sent to the configured
Groq transcription endpoint. Audio is never persisted. Without voice consent,
MindMate uses the existing on-device Whisper adapter only when speech-model
weights are configured; otherwise it explains how to enable online dictation.
Submitting a recording now transcribes and sends its words automatically; Cancel
stops delivery of late results. Unknown ASR confidence does not qualify Twin learning.

Safety checks, verified crisis resources, the crisis latch, explicitly saved
notes, consent flags, and history (only after the device-history toggle is
enabled) stay on this device. Logs and `?debug=1` metrics never include message
text, prompts, responses, tokens, or audio.

The verified crisis registry contains only resources declared in
`ai_engine/chat/crisis.py`. The page never lets a model invent crisis phone
numbers or URLs.

## Existing modules

```text
ai_engine/app.py                 Streamlit shell and route integration
ai_engine/chat_page.py           Light Chat with MindMate page
ai_engine/chat/                  Safety, streaming, providers, notes, files
ai_engine/llm/                   OAuth, compatible provider, fake provider
ai_engine/retrieval.py           Local RAG query understanding/retrieval
ai_engine/personalization/       Safety Governor and Digital Therapeutic Twin
ai_engine/life_map/              Consent-gated Journal/Life Map storage
ai_engine/video_chat/            Existing consent-gated Video Chat/STT/TTS
docs/chat/                       Chat architecture and verification record
docs/llm-migration/              Provider/OAuth migration audit and decisions
tests/                           Unit/integration coverage
```

## Testing

Run the complete suite:

```bash
.venv\Scripts\python.exe -m pytest -q
```

Run the chat-focused checks:

```bash
.venv\Scripts\python.exe -m pytest -q tests/test_chat_core.py tests/test_chat_page.py
```

Run browser verification (requires a running app on 8501):

```bash
.venv\\Scripts\\python.exe -m pip install playwright
.venv\\Scripts\\python.exe -m playwright install chromium
.venv\\Scripts\\python.exe scripts/verify_chat_ui.py
```

The browser runner starts an isolated fake-provider server on 8502, uses
throwaway notes/consent, and captures desktop/tablet/mobile and interaction
screenshots. It never signs in to your account or sends messages to a live AI.
Set `PLAYWRIGHT_CHROMIUM_EXECUTABLE` if using an existing Chromium installation.

For a network-free Python test run, set `HF_HUB_OFFLINE=1` and
`TRANSFORMERS_OFFLINE=1` to keep embedding-model checks local.

Run a syntax check:

```bash
.venv\Scripts\python.exe -m compileall -q ai_engine tests
```

All provider, OAuth, STT, attachment, safety, and UI tests use fakes or
injected transports. No live credentials are required. A live connected reply
is not claimed unless you sign in or configure a compatible endpoint yourself.

## Troubleshooting

### `AI not connected`

Open **Settings → AI Provider**, enable cloud-AI consent, and choose
**Continue with ChatGPT**. If you prefer a compatible endpoint, enter its
base URL and key in the same panel (the key is stored server-side only). The
page remains usable through the calm offline response.

### Signed in, but Chat still shows “AI not connected”

Settings and Chat now share the same OAuth client and consent file. The
credential store also checks its established encrypted fallback when Windows
keyring reads succeed but writes fail. Reload `http://localhost:8501/?nav=chat`
after sign-in. With cloud consent enabled, the badge should read
**Private · Cloud AI**. Fixture mode (`?fixture=reference`) deliberately stays
offline and must not be used to check a real connection.

If the badge is still disconnected, check **Settings → AI Provider** for missing
plan permission or disabled cloud consent. Do not paste tokens into the chat.

### Replies are slow / model and thinking settings

This installation explicitly prefers **GPT-6 Luna (`gpt-6-luna`)** with
**`reasoning.effort: "none"`**. Its account visibility and one real OAuth
response were verified. The previous auto-selection already chose Luna but
omitted the effort, leaving the provider's medium default in effect.

Settings → AI Provider and Chat's info popover show the preference. `?debug=1`
reports the actual provider/model, fallback flag and first-sentence/total
latency without message content. Model/effort overrides are in your ignored
`ai_engine/.env`; never commit that file.

Chat now reuses speech/reply connections, skips catalog lookup for an explicit
model, uses only one sentence safety buffer and repaints active work every 100 ms.
Twin preparation no longer blocks painting the sent message. Emotional narration
skips cold retrieval even when long; explicit technique/help requests may still
use bounded retrieval (400 ms, four 600-character snippets).

Latest synthetic warm measurements: Groq transcription **234–239 ms**, first
safety-checked reply from server-received audio **2.58–2.64 s**. The remaining
Luna first-token wait is about **2.1 s**; sub-second answers are not claimed.
See [`docs/chat/LATENCY.md`](docs/chat/LATENCY.md) for cold/loaded-machine results,
browser timing, exact scope and test evidence. These are not physical-device
or response-time guarantees.

### Dictation is unavailable

For **Video Chat**, save a Groq key in **Settings → Voice & video**, press
**Test Groq connection**, then enable **Microphone** and press **Start session**
in a new call. Local Whisper is not supported in Video Chat. The environment
`GROQ_API_KEY`, if set, overrides the saved key; update it and restart if it is stale.

For **Chat dictation only**, the existing optional `MINDMATE_WHISPER_MODEL`
path remains supported, or enable Chat's separate Groq voice consent.
No raw audio is saved by MindMate. Typing remains available in both routes.

### An attachment cannot be read

Use a UTF-8 `.txt`/`.md` file or a text-based `.pdf` under 5 MB. Scanned PDFs
may not contain extractable text. The UI reports truncation and never stores the
original file.

### RAG is unavailable

Retrieval is optional and local. The chat still works with the provider's
bounded prompt or the offline grounding content. Rebuild the existing vector
store only when the dataset is already available; retrieval failure must not
blank the page.

### Crisis response

Crisis detection is local and bypasses the cloud provider. The session stays in
the safety-latched tone until a new conversation is started; experimental Twin
learning, suggestion chips, and note suggestions remain disabled in that
session.

## Human steps remaining for a real cloud run

1. Start MindMate locally.
2. Open Settings and complete the ChatGPT sign-in once (or configure an
   OpenAI-compatible endpoint such as Groq/OpenAI/OpenRouter).
3. If dictation through Groq is desired, supply `GROQ_API_KEY` and enable the
   voice consent toggle.

The automated verification report in `docs/chat/PROGRESS.md` and the final chat
summary distinguish fake-provider coverage from anything exercised with a live
account.
