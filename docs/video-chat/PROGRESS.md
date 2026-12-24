# Video Chat progress

## Current state

The existing Streamlit Video route embeds the capability-authenticated loopback
voice/vision UI. Source archives, saved credentials and user data are preserved.

- Groq-only `whisper-large-v3` transcription: no local Whisper model/fallback,
  safe errors and explicit Settings connection test.
- Better short/quiet speech, 500 ms endpointing, auto-submit with uncertainty
  labels and automatic guarded spoken replies.
- Saved GPT-6 Luna / reasoning `none`, short text history, no RAG/catalog/Twin/
  visual context on the critical reply path; persistent HTTP pools. The launcher
  does not start Ollama. Unavailable Luna is labelled rule-based local support.
- Short provider-free dialog: online recognition and replies are included on
  Start (version 2 acknowledgement), with an online-processing notice; no separate
  provider switches. No capture/inference/consent write merely viewing the page.
- **Speaker feedback fix:** half-duplex microphone/uplink pause during queued and
  playing speech plus a 600 ms echo tail. Independent pre-VAD server discard,
  stale-frame rejection and pre-roll reset. Listening resumes automatically;
  **Talk now** explicitly interrupts. Applies to Piper and local browser voices.
- Independent camera/cues, captions/text fallback, local crisis latch and explicit
  reviewed Journal/Twin summaries remain intact.

Implementation/configuration and limits: [ECHO_PROTECTION.md](ECHO_PROTECTION.md).

## Latest verification

- **361 Python tests** passed; four existing deprecations (`echo-python-tests.txt`).
- **86 targeted voice/echo tests** passed (`echo-targeted-tests.txt`).
- **19 synthetic browser checks** passed (`echo-browser-tests.txt`), including
  actual-worklet digital speaker loopback, mocked local browser speech, no
  self-triggered turn, automatic resume, stale frames and Talk now.
- **4 read-only production Video checks** (`echo-production-browser-tests.txt`);
  no session start, device access, upload or saved-preference change.
- **7 read-only Settings checks** (`../settings/echo-browser-tests.txt`).
- Python compileall and Node syntax checks passed. Production restarted; health ok.

## Honest limits

- Live synthetic Groq/Luna/Piper previously succeeded with **4.65 / 3.56 s** to
  first server audio, endpoint pause included; warmed Piper and no physical
  speaker measurement (`LUNA_VOICE_BENCHMARK.json`). No new live calls for this fix.
- **One-second generated voice target not achieved**; cloud first-token wait is
  still substantial. No canned acknowledgement is substituted for the answer.
- Physical microphone/speaker acoustics, facial validity and subjective speech
  quality remain unverified. Digital-loopback checks are not acoustic proof.
- Half-duplex intentionally ignores speech over assistant playback; Talk now
  interrupts and listening resumes after the short echo-clear delay.
- Earlier broader protocol/privacy/UI-comparison reports remain incomplete.

## Historical evidence

`GROQ_ONLY.md` records the previous migration/removal (78,203,619 bytes of Video
Whisper artifacts) and old verification counts, not the current dialog/cloud
policy or credential status. Old all-local `BENCHMARK.json` is not current Luna
performance. The original dirty migration and damaged legacy Twin store remain
preserved; this Video fix does not claim recovery of old data.

Latest source-only safety net: `_archive/video-before-echo-loop-fix/source.zip`.
