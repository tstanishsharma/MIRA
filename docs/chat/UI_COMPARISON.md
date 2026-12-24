# Chat UI comparison — verified repair

## Sources of truth

- Supplied image copied to `docs/ui-reference/chat-reference.png` (1600×900).
- Proportion/behaviour spec supplied by the user; verification viewport 1672×941.
- Follow-up override: **remove the top-right settings gear/avatar, enlarge cards moderately, and keep the page inside one window without page scrolling**.

## Region review

| Region | Before repair | Verified result |
|---|---|---|
| Background/type | Mixed dark widget surfaces; unhosted font fallback | Light #EEF2F9→#E4EAF5, bundled Inter, navy text; no external font host |
| Shell | Brand low down, provider expander below encouragement | Brain-circle wordmark at top, outline-icon navigation, active periwinkle Chat pill, encouragement anchored at bottom |
| Top-right icons | Decorative gear/profile controls wasted vertical space | Removed entirely as explicitly requested |
| Chat surface | Tall document extending below viewport | At 1672×941: x≈258, y=24, width≈1030, height=893; bottom=917, leaving 24px |
| Header | Info/menu floated into a separate full row | Title/subtitle, honest status+info pill and overflow in one compact header with divider |
| Messages | Small type, unbounded list/layout gaps | 50px avatars, 21px Inter bubbles, lavender/grey surfaces, 12-hour timestamps, polite live region; thread alone scrolls |
| Chips | Rectangular and widely separated; missing visible icons | Three centered white pills, outline icons; phone row scrolls horizontally |
| Composer | Black form plus standalone upload/recorder strips below fold | Single white 100px rounded composer, paperclip/divider, reviewable text, microphone circle, paper-plane send; real square Stop while generating |
| Your space | Centered sprout and overly tall layout | Left-aligned mint circle, heading/supportive copy/divider in a complete translucent card |
| Notes | Only heading inside card; empty state/footer outside | Heading, centered empty state, dynamic lock/footer and note CRUD share one bounded card; 14px rail gap |
| Connected status | Signed-in fallback credentials reported disconnected | Actual user's existing account recognized after restart; `Private · Cloud AI`, no Connect notice (`verified-connected.png`) |
| Smaller screens | Content extended below screen | 1100px icon rail and Notes modal; 390px compact header, bottom tabs, Notes modal; composer remains in viewport |

## Evidence

Reproducible command, with production app on 8501:

```text
.venv\Scripts\python.exe scripts/verify_chat_ui.py
```

See `UI_VERIFICATION.json` and `ui-browser-test-output.txt`. Screenshots:

- `screenshots/before-repair.png` — actual original broken page.
- `screenshots/verified-desktop.png` — 1672×941 reference fixture.
- `screenshots/verified-wide.png` — 1917×907 (user's screenshot proportions).
- `screenshots/verified-tablet.png` — 1100×900.
- `screenshots/verified-mobile.png` — 390×844.
- `screenshots/verified-streaming.png`, `verified-error.png`.
- `screenshots/verified-attachment-notice.png`, `verified-not-connected.png`, `verified-crisis.png`.
- `screenshots/verified-connected.png` — real saved-account recognition, welcome only, no live reply requested.

The browser runner asserts panel/composer viewport bounds and no horizontal page overflow. It also verifies Enter/Shift+Enter, visible partial sentences, upstream Stop, error Retry without duplicate turns, notes CRUD, attachment acknowledgement, fake microphone/STT review, mock OAuth handoff, and offline grounding/crisis bypass. Unexpected browser hosts and JavaScript errors fail verification.

## Deliberate differences / limits

- The user's follow-up overrides exact reference geometry: no gear/avatar, cards start at 24px rather than under the original top bar.
- Privacy badge/footer are dynamic and honest, not the image's static “Local & Private” copy.
- Overflow adds New/Clear/Export. Small-screen Notes opens a dialog rather than adding a scrollable page section.
- Native file chooser/audio controls preserve browser accessibility; audio is confirmed for transcription, then the transcript is reviewed before a separate send. Automatic VAD is not claimed.
- This is a close region-by-region visual match, **not a claim of zero pixel difference** to a blurred reference image.
- Provider streaming, cancellation, dictation and OAuth handoff interactions were exercised with fakes. The real account's saved connection state was verified, not live generation or hosted transcription.
