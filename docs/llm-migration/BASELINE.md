# Pre-migration baseline

Date: 2026-10-19 (Asia/Kolkata)

- Existing branch: `chat-page`.
- Existing commit: `77f209c` (`Add digital therapeutic twin`).
- Safety tag created: `pre-llm-migration`.
- Working branch created: `llm-migration`.
- The worktree already contained uncommitted MindMate rewrite/generated-file
  changes; this migration preserved that state rather than discarding it.

## Baseline command

```text
C:\Users\KRISHK~1\OneDrive\Desktop\Mental-Health\.venv\Scripts\pytest.exe -q
```

Result before the migration: **collection failure**.

```text
ai_engine/services/assistant.py:381
IndentationError: expected an indented block after 'if' statement on line 380
```

Pytest also reported a pre-existing `langchain-community` deprecation warning.
No passing-test count is claimed for the baseline because collection stopped.

The baseline app was not usable until that syntax error was repaired. The old
RAG startup path also probed local Ollama, so a daemon-free startup check was a
required migration gate.

## Behavior protected by the baseline

- Streamlit Chat, Video Chat consent/session controls, Life Map local storage,
  retrieval metadata, Twin personalization, and fixed crisis response.
- Existing Chroma collection and HuggingFace `all-MiniLM-L6-v2` embeddings.
- Local crisis detection before retrieval/personalization/generation.
