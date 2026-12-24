# Changelog

## Speaker feedback loop fix and short start dialog
- Disable microphone tracks and suppress uplink while assistant audio is queued/playing, through sentence gaps and a 600 ms echo-clear tail. Server independently drops playback/tail PCM before VAD/STT; old pre-roll and stale worklet frames cannot become another turn.
- Apply identical protection to Piper and device-local browser voices. Replace loudness-based automatic barge-in with **Talk now** on the mic control; automatic listening resumes afterwards.
- Short provider-free start dialog: removed configuration/status paragraphs and provider switches. Online recognition/replies are included on Start (version 2 acknowledgement), with a brief online-processing notice; no devices/inference on page open.
- Current voice path: quieter/shorter speech capture, auto-submission with uncertainty labels, Groq-only ASR, saved GPT-6 Luna/none, HTTP pools and prepared local output. No Ollama startup or local generation fallback masquerading as Luna.
- Verification: 361 Python tests; 19 synthetic browser checks including real-worklet digital speaker loopback and mocked browser speech; 4 read-only production Video checks; 7 Settings checks. Physical-device acoustics remain unverified. See [ECHO_PROTECTION.md](ECHO_PROTECTION.md).
- Source-only archive: `_archive/video-before-echo-loop-fix/source.zip`.

## Groq-only speech-to-text
- Removed the active local Whisper adapter, partial transcription jobs, local provider override and setup downloads; deleted the four Video tiny-model artifacts (78,203,619 bytes). Other models/data/credentials are untouched.
- Groq `whisper-large-v3` uses in-memory mono 16 kHz WAV, language auto-detection and reported segment confidence. No automatic local/provider fallback or upload retry.
- Added safe specific key/auth/permission/rate-limit/network/response errors, a non-default HTTP User-Agent, response cleanup, and an explicit no-audio Settings connection test.
- Require independent microphone + Groq upload consent. Block microphone capture without a configured key; revoke/reconnect/end races discard pending results and release capture. Groq errors pause the mic while text remains available.
- Source-only backup: `_archive/video-before-groq-only/source.zip`. Details/evidence: [GROQ_ONLY.md](GROQ_ONLY.md).

## Safety net
- Archived 120 current source files in `_archive/video-chat-before-fix/source.zip` before replacing the old Video Chat route. No credentials, health databases or raw media in the archive.
- Saved the supplied design reference under `docs/ui-reference/video-chat-reference.png`.
- Established baseline: 229 passing tests, four existing deprecations.

## Repair (in progress)
- Replacing the form-based legacy route with the reference UI and an integrated loopback media transport. Existing legacy adapter APIs remain importable for compatibility and their original tests.
