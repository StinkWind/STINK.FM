# Reference-audio-informed generative composition

The artistic brief is the specification. Build an instrument that produces an original evolving experience, not a recording of a reference track. The first hardware audition supports this workflow; it does not prove that every model can hear audio or that audio input alone caused the improvement.

## Procedure

1. Establish the emotional and musical brief with the owner. Use lawful reference material; do not bundle recordings or reproduce protected melodies, distinctive arrangements or samples. Confirm that the actual agent can receive and analyse audio; if it cannot, request a human description and use a documented musical analysis.
2. Characterise pacing, harmony, register, orchestration, timbre, articulation, phrase shape, silence and large-scale dynamic arcs. Separate what was heard from what was inferred. Design original material.
3. Preserve an unmodified upstream baseline. Implement the smallest audible change and use a deterministic seed and fixed gain for comparisons. Keep expressive event rules distinct from the audio-rate render.
4. Render short diagnostic excerpts and a long representative performance. Compare at sensible matched levels. Where audio perception is available, have the agent listen, identify concrete issues and iterate; do not claim listening occurred if only numerical analysis or metadata was available.
5. Audit the musical arc, recurrence, articulation, rests, contrast and surprise. Use separate bounded random streams where independence is useful. Include user control and a deterministic bypass where applicable. Avoid adding voices or effects to conceal a weak musical idea.
6. Check headroom, clipping, DC, peak voice counts, state growth, CPU and pool limits, long soaks and untouched baseline behaviour. Build the real native target early: a desktop libc function may be absent on the freestanding platform.
7. Obtain human artistic acceptance separately from host, native and hardware tests. A physical install requires the device-safety skill and explicit approval. Preserve the approved render, source revision, seeds, hashes and evidence as a golden master.

## Weather and atmosphere

A procedural environment can maintain continuity between sparse phrases. Consider band-shaped noise, sparse droplet events, slow modulation and a separate stream for rare pitched phenomena. Start with existing buses, effects and voice slots rather than allocating new delays. Measure peak headroom at extreme settings; check deterministic bypass, independent event streams and bounded long-run state. These are design patterns, not guaranteed algorithms.

## Listening record

Record reference provenance, actual audio access (confirmed or unverified), musical intent, specific changes, comparison conditions, seed and duration, human response, and objective test results. Explicitly distinguish the agent's listening report from independently verified capability. Preserve uncertainty: successive refinement and better reasoning can also improve the result.

See [GENERATIVE.md](GENERATIVE.md), [DSP.md](DSP.md) and [TESTING.md](TESTING.md).
