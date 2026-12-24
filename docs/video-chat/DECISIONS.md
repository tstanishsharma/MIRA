# Decisions

- Preserve Streamlit navigation and existing pages; embed the integrated media UI from a loopback FastAPI service because continuous Web Audio cannot run in rerun-driven widgets.
- Isolate voice and vision WebSockets; a slow/missing face model must not interrupt the conversation.
- Video transcription is **Groq only (`whisper-large-v3`)**; latest reply choice is **GPT-6 Luna / reasoning none** through saved OAuth. No local LLM or RAG on the active voice path; TTS and vision remain local. This supersedes earlier local-only policies.
- The short provider-free dialog includes online recognition/replies on **Start session**, with an online-processing notice. Removed provider switches are not required; Microphone gates audio. Before Start, permissions/inference stay off. Timestamp the acknowledgement as consent version 2.
- Prevent speaker feedback deterministically rather than guessing from RMS: pause mic tracks/uploads during all assistant playback and for a 600 ms tail; drop the same PCM before server VAD/STT and reject stale browser frames. **Talk now** explicitly interrupts; no automatic voice barge-in during speech.
- Remove local Whisper loading/downloads from Video and remove its downloaded tiny weights. Missing/invalid Groq keys or provider failures must be visible, never silently transcribed locally. Keep text mode available and do not inherit Chat's consent.
- Automatic playback prefers `SpeechSynthesisVoice.localService === true`, otherwise prewarmed Piper WAV sentences. Never choose a potentially network-backed browser voice.
- Use a hand-authored illustrated avatar and warm room rather than copying a real person's photograph; its content is the permitted reference deviation.
- Camera, analysis, saving and Twin remain optional and initially off. Devices require their choice plus Start; previously saved choices remain editable. Recognition/replies are included by the disclosed Start action, not by merely viewing Video. Text-only remains usable.
- A crisis latch persists until the session ends; no experimental personalization, cue display, insights or Twin learning after crisis.
- Reuse the verified resource registry and output guard, never model-supplied contacts. Do not fetch resource links automatically.
- Reuse existing Twin snapshot/read API without `begin_turn` (it can write); persist learning only from an explicitly reviewed eligible session summary.
- Keep dirty incoming work intact; archive replaced source, avoid broad staging/commits that would accidentally capture personal data or unrelated migration work.
