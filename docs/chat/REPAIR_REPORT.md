# Chat fast voice/send repair

## Implemented

Regular Chat retains the existing light shell, canonical sidebar, native
composer, saved OAuth, notes, attachments, crisis rules and optional history.

- Nonblocking STT, cancel/late-result protection and automatic send after
  recording submission (no second transcript Send).
- Credential-free reusable network pools and one persistent async I/O loop.
- One sentence safety buffer, not two; failed raw fragments cannot mix into a
  fallback answer. Default library buffering remains backward-compatible.
- No model-catalog preflight for an explicit configured model; Luna/none retained.
- Short first sentence, optional Twin preparation off the send-paint path,
  selective bounded retrieval and 100 ms polling only during work.
- Stage timing metadata in Chat debug; no message/audio/credential logging.
- Chat voice permission remains user-controlled. Unknown ASR confidence cannot
  become Twin learning; pending attachment acknowledgement remains mandatory.

## Verified

380 Python tests; 41 targeted Chat tests; 20 Chat browser checks; 19 Video
browser regressions. Compileall passed; production restarted and healthy.
See [LATENCY.md](LATENCY.md) for evidence files and measurement boundaries.

Warm real synthetic speech recognition: 234–239 ms. First guarded reply from
server-received audio: 2.58–2.64 s, versus the earlier warm 3.31 s sample. Cold
and initial loaded-machine results remain disclosed. The remaining ~2.1 s Luna
first-token wait is not described as fixed or sub-second. No physical-device
performance guarantee, user-history benchmark or microphone quality claim.

The initial new safety regression test exposed a pre-existing medication-change
instruction gap; the deterministic guard was extended and all tests rerun.
The initial failed targeted output is preserved separately, not counted as a pass.

## Not changed or claimed

No silent cloud/provider switch, no credentials reset, no recording storage,
no deletion of personal history or incoming migration work. Video keeps its
independent Start acknowledgement and echo-safe half-duplex behavior. Automatic
speech endpointing in regular Chat's native recorder and sub-second Luna replies
are not implemented/claimed; submit the recording when finished.
