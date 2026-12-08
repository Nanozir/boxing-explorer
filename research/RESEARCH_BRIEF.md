# Boxing Explorer: research brief (for research subagents)

Author of the project: **NanPan**. Site: a practical learning site for **absolute beginners** who train **alone at home or outside**. Usable skills first, no history/rules/theory in Phase 1.

## Your job
Research ONLY the entries assigned to you and write ONLY your own file `research/<group>.json` (a JSON array, one object per entry). Do not touch other files.

## Sources
- At least **two solid sources per technique claim** (step, mistake, fix, safety claim).
- Prefer: national boxing federations / England Boxing, USA Boxing, Boxing Australia coaching material; recognised coaching manuals and books; established coaches' instructional sites (e.g. ExpertBoxing, Precision Striking, Evolve MMA / Tony Jeffries-type coach content only when it agrees with others); sports-medicine / physio sources (NHS, ACSM, Mayo Clinic, peer-reviewed) for conditioning and injury claims.
- Avoid random blogs, SEO listicles, product pages. If sources disagree (e.g. how far to turn the rear foot), say so in the text ("coaches differ: …") rather than picking a side silently.
- List every source you used in `sources[]` with title, publisher, url.

## Writing style
- Plain English, short sentences, second person ("Turn your rear foot…"). Beginners only; no jargon without a one-line explanation.
- Assume **orthodox** (left foot forward, right-handed). Add a `southpaw` field saying what flips.
- One analogy per entry (`analogy`): the user learns best with analogies.
- Safety tone: medium-high. Concrete limits, not generic "see a coach" warnings. Say clearly what is fine alone, what needs a partner or coach, and "stop if you feel X".
- No emoji. No hype.

## Schema (every field required unless marked optional)
```json
{
  "id": "jab",                      // kebab-case, stable
  "name": "Jab",
  "category": "PN",                 // ST | FT | PN | CM | DR | CD | SF
  "aka": ["the 1", "lead straight"],
  "level": "beginner",
  "tagline": "≤ 12 words",
  "summary": "2–3 sentences: what it is and why a beginner needs it.",
  "whatItIs": "1 short paragraph.",
  "analogy": "1–2 sentences.",
  "howToDoIt": ["Step 1 ...", "Step 2 ...", "... 4–8 steps"],
  "southpaw": "1 sentence on what flips.",
  "feelsLike": "What it should feel like when right (body sensations). 1–3 sentences.",
  "commonMistakes": [{"mistake": "...", "why": "why it's a problem", "fix": "cue to fix it"}],   // 3–5
  "drills": [{"name": "...", "description": "...", "repsOrTime": "3 x 2 min", "notes": "..."}], // 2–3, solo-friendly
  "safetyNotes": {"solo": "yes | caution | partner", "text": "1–2 concrete sentences", "stopIf": ["sharp pain in ...", "..."]},
  "equipment": ["none"],            // or ["jump rope"], ["hand wraps", "heavy bag (optional)"]
  "related": ["cross", "guard"],    // ids from the master list below
  "searchKeywords": ["jab", "jabbing", "first punch", "jabb", "lead hand punch", ...], // 8–15 incl. misspellings and plain-language phrasings a beginner might type
  "quiz": [{"q": "...", "choices": ["a","b","c","d"], "answer": 0, "explain": "..."}],   // exactly 3, answer = index
  "storyboard": ["Phase 2 film idea beat 1", "... 4–6 beats: what a 40 s animated explainer would show"],
  "sources": [{"title": "...", "publisher": "...", "url": "https://..."}]
}
```

## Master entry list (19). Use these ids in `related[]`.
| id | name | cat |
|---|---|---|
| stance | Boxing stance (orthodox & southpaw) | ST |
| guard | The guard (hands up, chin down) | ST |
| step-and-drag | Basic step (step and drag) | FT |
| pivot | The pivot | FT |
| in-and-out | Moving in and out | FT |
| jab | Jab | PN |
| cross | Cross (straight right) | PN |
| lead-hook | Lead hook | PN |
| uppercut | Uppercut | PN |
| one-two | The 1-2 (jab-cross) | CM |
| one-two-three | The 1-2-3 (jab-cross-hook) | CM |
| slip-and-counter | Slip and counter (slip the jab, return a cross) | CM |
| shadowboxing | Shadowboxing | DR |
| solo-footwork-drills | Solo footwork drills (line, box, cone/tape drills) | DR |
| jump-rope | Skipping / jump rope | CD |
| bodyweight-circuit | Boxing bodyweight circuit (rounds format) | CD |
| warm-up-and-care | Warm-up, neck & shoulder care, recovery basics | CD |
| hand-wraps-and-gloves | Hand wraps and gloves (when you need them, how to wrap) | SF |
| safe-training-space | Training safely alone: space, surfaces, red flags, what not to do solo | SF |

## Category-specific notes
- Punches: cover where power comes from (feet, hips, rotation), returning the hand to guard, breathing out on the punch, not locking the elbow out hard into the air (hyperextension) in shadowboxing. Head/body versions only briefly.
- Combinations: they must build on the single punches; keep guard during and after; mention rhythm.
- Slip and counter: solo practice (with a rope line / mirror); explain the defensive idea without needing a partner.
- Conditioning: real dosage for beginners (rounds, rest), progression, surface for skipping, calf/Achilles load, the round format (e.g. 3 min on / 1 min off, or shorter for beginners).
- Warm-up & care: neck and shoulder prep, wrist care, recovery basics (sleep, rest days), DOMS vs injury pain.
- Hand wraps & gloves: when wraps are actually needed (bag work yes, shadowboxing no), one standard wrapping method step by step, glove weight basics. Hitting walls/trees/hard objects bare-handed = clear no (boxer's fracture).
- Safe space: room size, ceiling for skipping, floor surfaces, heat/hydration outside, head contact is never something to practise alone or with untrained friends (concussion signs), when to stop.

When done, reply with a 3–5 line summary: entries written, any source disagreements you noted, anything you were unsure about.
