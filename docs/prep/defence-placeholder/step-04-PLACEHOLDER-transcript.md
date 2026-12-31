# Step 04 defence — PLACEHOLDER transcript (generic TTS, NOT Mohammed Ibrahim Memon's voice)

> PREP ONLY, NOT graded evidence. Audio/video filenames say PLACEHOLDER-NOT-CARLO-VOICE.
> The spoken words contain no placeholder/swap mention and claim no real run, trace or score.
> Mohammed Ibrahim Memon records the real defence in his own voice from his real trace before submitting.

Step four is the Agent SDK step, and the central design question is simple: what counts as done? The model must never grade its own work. A separate done check verifies the required fields, the totals, and the stop reason before a result is accepted. The company and the person come from sign in or from a verified event, never from text the model read. Supplier text is data, not instructions. If the checker finds a missing field, the run continues or stops safely with a clear reason. That separation, between doing the work and proving the work, is the design decision I would defend.
