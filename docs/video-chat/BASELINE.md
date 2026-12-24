# Baseline — before Video Chat repair

- Existing branch: `llm-migration`, heavily modified/untracked source and deleted old `AI-engine/` files. No reset, clean, broad staging or destructive migration performed.
- Backup refs: `pre-video-chat`; work: `video-chat`. A ref alone cannot snapshot dirty files, so actual source is also archived at `_archive/video-chat-before-fix/source.zip` (120 source files, excludes secrets, personal databases and model caches).
- `.venv/Scripts/python.exe`: Python 3.12.13; Streamlit 1.63. Existing running app: http://localhost:8501/.
- `HF_HUB_OFFLINE=1 TRANSFORMERS_OFFLINE=1 .venv/Scripts/python.exe -m pytest -q`: **229 passed, 4 existing warnings, 33.65 s**. Full output: `baseline-tests.txt`.
- Legacy video page: dark form instead of reference; optional WebRTC; single latest audio chunk; manual transcription; type-and-submit reply; local pyttsx3 audio would play on the Python host rather than being streamed to the caller. Combined camera/mic consent, no separate cue-analysis consent, no continuous state machine or interruption.
- Original supplied broken screenshot copied to `screenshots/before-repair.png`; reference at `../ui-reference/video-chat-reference.png`.
- Hardware: Windows 11 Home Single Language, Intel Core i3-N305 (8 logical processors), Intel UHD integrated graphics; 8054264 KiB usable RAM, 1465632 KiB free at inspection; 14,439,104,512 bytes free on C:. CPU-only low-resource mode is appropriate.
