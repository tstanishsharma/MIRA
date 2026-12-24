# Automatic voice: speaker-feedback prevention

## Fixed behavior

Previously, microphone frames continued to upload during assistant playback.
AEC plus a stronger RMS/barge-in threshold could still treat loudspeaker output
as a person, cancel the reply, transcribe it and generate another reply.

The active path now uses **echo-safe half-duplex**, not a louder threshold:

- Before queued/decoding speech can play, disable microphone audio tracks and
  suppress PCM uploads. Keep the pause across sentence gaps and browser/Piper output.
- After speech ends, fails or is explicitly interrupted, wait **600 ms** for
  speaker/room echo to clear, then automatically re-enable listening.
- Timestamp AudioWorklet frames. Reject pre-resume frames and frames delayed
  more than 250 ms, so main-thread backlog cannot replay old speaker leakage.
- Independently drop queued/playback/tail audio **before server VAD/STT**. Reset
  VAD/pre-roll so suppressed sound never carries into the next utterance.
- Stale playback acknowledgements cannot release queued output. Playback failure
  acknowledgements and watchdog timeouts also clear the echo tail safely.
- During playback, the microphone control becomes **Talk now**. Clicking it
  cancels generation/queued speech and resumes capture after the echo-clear delay.
  **M** remains mute/unmute. Speaking over a reply is deliberately not a voice
  interruption; speaking while the assistant is only thinking can still cancel it.
- The status displays **Speaking · mic paused**, then **Clearing speaker echo…**,
  then **Listening**. More explains the pause without requiring another switch.

Browser AEC/noise suppression/AGC remain enabled, but they are not the sole
protection. The microphone permission/stream stays available for automatic
resumption; this is a disabled-track/uplink pause, not a permission revocation.

`MINDMATE_VIDEO_ECHO_TAIL_MS=600` is optional; increase up to 2000 for unusually
reverberant rooms and restart. Allowed range is 300–2000 ms; no off setting.
No semantic text deduplication is used: a person may legitimately repeat words.

## Current start and cloud processing

The shortened start dialog has no provider-status paragraphs or extra provider
switches. It states: “Voice and text are processed online; raw media isn’t saved.”
Recognition/replies are enabled by **Start session** (version 2 acknowledgement).
Microphone still controls audio capture; camera, facial cues, transcript saving
and reviewed Twin learning remain separate choices. Opening the route/dialog
alone starts no microphone capture, speech upload or AI inference and writes no
new consent. Saved optional choices are preserved rather than reset.

Configure the Groq key in Settings → Voice & video and the saved ChatGPT account
in Settings → AI & connections. The actual pipeline is:

1. Quiet/short-speech VAD: 300 ms pre-roll, 60 ms onset, 500 ms silence endpoint.
2. In-memory bounded speech gain → Groq `whisper-large-v3`, no local fallback.
3. Nonempty recognition automatically submits; uncertain recognition is labelled
   and asks the model to clarify. Unknown/low confidence does not qualify Twin learning.
4. Saved OAuth → `gpt-6-luna`, reasoning `none`, streaming, `store=false`.
   Only current text and at most four short recent messages; no camera, Twin or
   rolling-summary context, model-catalog lookup or RAG on this path.
5. Guarded short sentences → genuine device-local browser voice if installed,
   otherwise prewarmed Piper. Missing cloud generation is labelled local support.

Keys remain server-side. No raw media is saved. Existing local crisis detection,
verified resources, output checks, consent revocation and reviewed-summary rules
remain enforced. Pausing speaker feedback is not a relaxation of these controls.

## Verification

- **361 Python tests passed**, four existing dependency deprecations:
  `echo-python-tests.txt`. Targeted voice/echo suite: **86 passed**.
- **19 synthetic browser checks passed**: `echo-browser-tests.txt` and
  `UI_VERIFICATION.json`. One test connects actual Web Audio speaker output back
  into the real AudioWorklet input: no reflected frames are uploaded, no extra
  transcript/reply appears, and capture automatically resumes. Another exercises
  mocked device-local browser speech with injected loud echo frames. Tests also
  cover stale frames, Talk now, mute, reconnect, crisis and privacy boundaries.
- **4 read-only production Video checks**: `echo-production-browser-tests.txt`.
  No production session start, capture, upload, consent change or saved-data write.
- **7 read-only Settings checks**: `../settings/echo-browser-tests.txt`.
- Python compileall and Node syntax checks for app/worklet passed. Production was
  restarted with the updated code and health returned `ok`.
- Source-only safety net: `_archive/video-before-echo-loop-fix/source.zip`.

The first browser run exposed a test-focus issue: typing a follow-up kept focus
in the composer, where letter shortcuts must not fire. The test now focuses a
call control before exercising C/M; the product retains normal text-entry behavior.

## Limits and latency

These are deterministic digital-loopback and synthetic-media checks, **not a
physical microphone/speaker test**. Long room reverberation or another application's
speech/audio may still need device-specific testing. Half-duplex intentionally
cannot hear a person speaking over the assistant; use Talk now to interrupt.

The earlier real synthetic Groq → Luna/none → Piper benchmark completed without
fallback: first server audio **4653.55 / 3555.53 ms**, including the simulated
500 ms endpoint pause. Piper was warmed; physical playback was not measured.
These figures predate the echo fix, not a fresh acoustic or speed benchmark.
**Sub-second substantive voice replies have not been achieved.**

An explicit new live test is available (synthetic speech, Groq upload and account
usage authorized by flags; timings/metadata only):

```bash
.venv/Scripts/python.exe scripts/benchmark_video_luna.py --live --allow-groq --allow-luna --runs 2
```

Historical local-only and Groq-only reports remain historical; current evidence
is separated rather than presented as a physical-device or sub-second result.
