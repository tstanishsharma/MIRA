# Digital Therapeutic Twin Audit

## Current architecture

- `ai_engine/app.py` owns the Streamlit session, chat history, feedback, and
  page navigation.
- `ai_engine/rag_pipeline.py` owns retrieval-to-provider generation. Its callable
  returns a reply plus retrieval metadata and exposes `.retrieve()` for the UI.
- `ai_engine/personalization/engine.py` is the existing personalization
  boundary. It estimates mood, applies the crisis override, selects a strategy,
  stores a pending turn, and records the next-turn outcome.
- `ai_engine/personalization/mood.py` is a deterministic lexicon heuristic.
- `ai_engine/personalization/safety.py` is the hard safety governor. Crisis
  messages must bypass experimentation and receive the fixed safety response.
- `ai_engine/personalization/store.py` is the local SQLite persistence layer for
  strategy arms, pending turns, interactions, and mood samples.
- `ai_engine/personalization/twin_ui.py` renders the existing strategy bars,
  mood chart, journey, and explanations.

The repository does not currently contain an EWMA model, state-space filter,
counterfactual planner, perception calibration layer, or replay log. The
existing Thompson learner remains the compatibility path while the new Twin is
introduced behind explicit interfaces.

## Integration interfaces

1. **Perception**: `observe(text, response_text=None,
   expected_strategy=None) -> PerceptionObservation`. It emits bounded mood,
   stress, engagement, emotion probabilities, uncertainty, crisis status, and
   optional strategy-fidelity evidence.
2. **Twin core**: `predict(control)`, `update(observation)`,
   `select_strategy(prefer)`, `record_reward(strategy, reward)`, and
   `snapshot()/restore()`. It is numerical only and has no authority over
   safety.
3. **Planner**: `plan(observation) -> CounterfactualPlan` and
   `replan(observation, previous_plan)`. It is allowed to choose a strategy only
   after the safety governor says the turn is non-crisis.
4. **Backend**: the existing `AdaptiveInterventionEngine` remains the public
   app boundary. Twin integration must be best-effort, SQLite-backed, replayable,
   and must fall back to the current Thompson/RAG behavior on failure.
5. **UI**: panel data is extended with Twin posterior state, uncertainty bands,
   forecasts, effectiveness, and a plain-language decision explanation. All
   labels remain estimates/associations, never clinical conclusions.

## Safety and reproducibility constraints

- `is_crisis_message()` is checked before planning, learning, or crediting a
  previous strategy.
- Crisis turns never enter a reward update or counterfactual experiment.
- The numerical core uses seeded NumPy generators and JSON snapshots for
  deterministic replay.
- Optional MiniLM fine-tuning is local-only and lazy; normal app startup never
  downloads or trains a model.
- Simulation metrics are synthetic policy comparisons only and must never be
  reported as clinical evidence.

## Implementation status

Completed in this repository:

- NumPy bounded state-space model, augmented Kalman filter, uncertainty-aware
  strategy learner, snapshots, and numerical tests.
- Local perception, temperature calibration, strategy-fidelity classification,
  and an optional local-only MiniLM fine-tuning path.
- Three-turn counterfactual planner with posterior sampling, risk scoring,
  replanning, and crisis gating.
- Synthetic-user benchmark for random, static, EWMA, Thompson, and Twin-planner
  policies.
- Existing engine integration with safety-preserving Twin preference, response
  validation, SQLite event logging, async updates, and replayable snapshots.
- Twin Inspector UI with state estimates, uncertainty ranges, forecasts, and
  response fidelity.

Still intentionally pending:

- Training or claiming performance for MiniLM on a real labeled local corpus;
  no such corpus or checkpoint is assumed by the app.
- Clinical validation, prospective user studies, and any claim that a strategy
  improves mental-health outcomes. The included benchmark is synthetic only.
- A live end-to-end cloud conversation requires the user to connect ChatGPT or
  configure an OpenAI-compatible provider.
