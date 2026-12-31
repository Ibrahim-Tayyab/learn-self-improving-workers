# Step 07 defence — PLACEHOLDER transcript (generic TTS, NOT Mohammed Ibrahim Memon's voice)

> PREP ONLY, NOT graded evidence. Audio/video filenames say PLACEHOLDER-NOT-CARLO-VOICE.
> The spoken words contain no placeholder/swap mention and claim no real run, trace or score.
> Mohammed Ibrahim Memon records the real defence in his own voice from his real trace before submitting.

Step seven is schedules, webhooks, and loops. The risk is not starting the worker. The risk is starting it twice. Every trigger carries a unique identity, and the worker claims that identity once, so a replayed webhook or a retried schedule cannot create duplicate work. The outer loop retries only work that is safe to repeat, with a limit, a delay, and a trace entry for every attempt. Governed actions still need human approval, and they settle exactly once. Deduplication, bounded retries, and a visible trace are what make an always on worker safe to trust.
