# Boxing Explorer: plan

Author: **NanPan**. Process from Materials Explorer's `BLUEPRINT.md`: questions → research subagents → plan → check subagents. Small phases, never everything at once.

## Phase 1: practical basics + search (current)
1. ~~Questions~~: answered in the brief (15–20 entries, absolute beginner, English with later language menu, medium-high safety, films later).
2. Research: 4 content subagents (stance-footwork, punches, combos-drills, conditioning-safety) → `research/<group>.json`, 2+ sources per technique claim. 1 photo subagent → `img/`, `img/credits-main.json`.
3. Build: `index.html` + `data.json` (19 entries) + `credits.json`.
   - Dark, photo-led sports-club look; condensed sans + one red accent.
   - Hash routes: `#home`, `#<category>`, `#<entry-id>`, `#about`, `#start` (beginner path).
   - Typo-tolerant search (weighted fields, stemming, did-you-mean).
   - Category filters, detail pages with: steps, "feels like", common errors, drills, safety box (solo OK / caution / partner), quiz.
   - All UI text in one `STR` dictionary so a language dropdown can be added later.
4. Check: technique reviewer subagent (against sources) + visual/UX reviewer (screenshots 390/720/1280).
5. Publish as a private claude.ai artifact; GitHub as the permanent copy.

### Entries (19)
| Code | Category | Entries |
|---|---|---|
| ST | Stance & Guard | stance, guard |
| FT | Footwork | step-and-drag, pivot, in-and-out |
| PN | Punches | jab, cross, lead-hook, uppercut |
| CM | Combinations | one-two, one-two-three, slip-and-counter |
| DR | Drills | shadowboxing, solo-footwork-drills |
| CD | Conditioning | jump-rope, bodyweight-circuit, warm-up-and-care |
| SF | Safety & Setup | hand-wraps-and-gloves, safe-training-space |

## Phase 2: films + design polish
- Film engine adapted from Materials Explorer (`videos.js` kit): stance diagrams, foot-position plates, punch-path arrows, "rotation" mechanism scenes.
- First 2–4 explainers (jab, stance, 1-2, pivot), two at a time, with one reviewer per batch.
- Design polish against the sports-site reference.

## Phase 3+
- More films, sound, language switcher (Swedish first?), rules/history/theory, compare two techniques, drill of the day, round timer.
