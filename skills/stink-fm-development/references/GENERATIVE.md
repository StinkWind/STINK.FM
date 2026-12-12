# Generative and autonomous instrument design

The FM-1 is a promising generative platform: bounded control-rate musical decisions can be less expensive than audio-rate synthesis. Compact state and schedulers may fit in a few KB, but this is a design hypothesis until measured for the specific instrument. This guide is about musical structure above the DSP.

## Design patterns

### 1. Layered generator
Independent parts (pad, bells, bass, lead, percussion) each with their own phrase length and density. Easy to make pleasant, easy to become predictable. Use it as a baseline, not a destination.

### 2. Independent clocks
Prime-length counters that never reset produce hours of non-repeating phase relationships. Let periods drift and lock by musical rules; give the player a way to nudge one clock. Harmony must be planned over the phase cycle or it becomes arbitrary.

### 3. Agent society with a shared field
Several voices with their own small genomes deposit, reinforce or erode material in a shared structure (a grid, a motif pool, a graph). Clusters form, mature and dissolve. This produces structure without a sequencer. Keep the field small, the update at control rate, and the rules musical.

### 4. Motif memory
Store phrases as compact fingerprints (contour, intervals, rhythm, register). Recall by similarity, then transform (transpose, invert, augment, thin out, re-orchestrate). The listener should recognise the return without hearing an exact repeat. Persist the memory if you want the instrument to have a history.

### 5. Call and response
One part proposes; another answers with a related but not identical phrase. A small table of who answered whom, and how it went, turns a delay effect into a relationship.

### 6. Evolutionary selection
Generate candidate phrases, score them cheaply (novelty, consonance, contour, recurrence), breed the best. Bound symbolic scoring and measure its cost; evaluate candidates before rendering and audition the winners.

### 7. Negative space
Track what has been said recently (density, similarity, register) and choose silence or a single event when the piece is full. Restraint is a compositional rule, not an absence of rules.

### 8. Feedback network
Short delay lines with filters and saturation breed rhythms from injected sounds. Always add DC blocking, limiting and a way to damp the network.

## A reusable architecture

```
main-loop control scheduler (e.g. 50 Hz or musical subdivision; not app_tick ISR)
  -> musical state machine / agents
  -> event queue (timestamped, bounded, lock-free)
  -> voice allocator (priority, age, fade-steal)
audio ISR
  -> consume queue at sample accuracy
  -> render voices -> effects -> limiter
main loop
  -> UI, persistence, slow analysis
```

Rules that keep it alive:

- **Bounded state.** Every agent, field and history has a fixed maximum.
- **Bounded density.** A governor that forces rests and caps voices.
- **A musical constitution.** Scale/mode, register bands, tension and resolution, phrase grammar.
- **Determinism for tests.** Seed every random stream; a fixed seed must reproduce the render.
- **A panic path.** One button releases everything.
- **Slow evolution.** Parameters move at control rate, not per sample.

## Memory and persistence

- Encode events in a few bytes (time delta, pitch, velocity, duration, voice, flags).
- Keep the journal in RAM; persist summaries or checkpoints through the store, not every event.
- Separate identity (what the instrument remembers) from settings (what the user chose) from projects (what they saved).
- Design a bounded loss window and validate it. Reboot and API failure tests alone do not establish power-cut durability.

## Evaluating generative music

Objective checks:

- no stuck notes, no clipping/DC, no unbounded density;
- voice count within the budget; CPU peak within limits;
- state round-trips; a 1-hour and an 8-hour soak;
- the same seed gives the same output.

Musical checks (human, separate from any render):

- Does it repeat too soon? Measure motif recurrence and compare with a reference.
- Does it develop? A blind listener should hear change over 10–30 minutes.
- Is it an ensemble or a pile? Ask whether parts seem to respond to each other.
- Does it stay interesting at low and high density?

Never claim musical quality from a compile or an objective render alone. Record listening tests separately, with the listeners and conditions.

## Anti-patterns

- Random note soup with a pretty name.
- An "emergent" system whose rules guarantee a fixed sequence.
- Unbounded density that clips after an hour.
- Non-deterministic tests.
- Saving every event to flash.
- Adding voices to hide a weak musical idea.
- A generative engine that ignores the panel: the player should be able to steer.

## Smallest useful proof

1. One generative rule, one voice, deterministic seed.
2. Two interacting rules, two voices; show the interaction in a log.
3. A 10-minute render; a human listens.
4. Add memory; show that a later phrase depends on an earlier one.
5. Add a governor and a panic; run an hour.

Only then build the full instrument.
