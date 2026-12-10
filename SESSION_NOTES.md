# Boxing Explorer: session notes (full handover)

Written so work can continue after the chat is compacted or in a new session. Author of the project: **NanPan** (never GTSA).
Last updated: 2026-12-08, Phase 1 in progress.

## 1. The user and how they want to work
- Keep answers brief; analogies help; remember repeated instructions; never use personal info; double-check math; never use bank info.
- Prefers visual answers; always include links to things found.
- Personal projects: ask before web searches. For this project the brief itself grants thorough research (2+ solid sources per technique claim).
- Process (from Materials Explorer `BLUEPRINT.md`): questions → research subagents (one per category group) → `PLAN.md` → check subagents (technique + visual/UX) before each phase ships. Small phases. Commit after every step.
- Usage limits: be economical with subagents.

## 2. Brief (locked answers)
- Absolute beginners, training alone at home or outside. Practical skills first; theory/history/rules later.
- Phase 1: 15–20 entries + search. We chose **19**.
- English primary; all UI text in one `STR` dictionary in `index.html` so a language dropdown can be added later.
- Safety: medium-high. Concrete limits ("fine alone", "needs a partner", "stop if…"), not constant "go to a gym".
- Visual: dark, photo-led sports-club look, bold condensed headlines, one red accent. Avoid AI clichés (cream+serif+orange, rounded shadow cards, gradient blobs, emoji).
  - The brief mentions an attached screenshot of boxing templates; it was **not attached** in this session, so the written design notes were used. Ask the user for it before the Phase 2 design pass.
- Films later (Phase 2), same style as Materials Explorer.
- Licences: CC0, PD, CC BY, CC BY-SA, Unsplash, Pexels. Never NC/ND.

## 3. Where things live
- Local working copy: `/home/claude/boxing-explorer` (cloud container, temporary).
- GitHub: https://github.com/Nanozir/boxing-explorer, branch `main`, remote `origin`. The user created it with a one-line README commit, merged with `-X ours`. Push: `git push -q origin main`.
- Reference project: `Nanozir/materials-explorer` (public), cloned read-only to `/home/claude/nanozir/materials-explorer`.
- Commit trailers: `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` and `Claude-Session: https://claude.ai/code/session_01HGSJPud5xGttpBDBwspPtG`. git user.name `NanPan`.

- **Live site** (private claude.ai artifact, owner-only): https://claude.ai/artifact/5G6jE6dK39nJSottXfvP55
  - slug `22803dc0-3dab-4cde-b2e3-c8674b3a7fac`, version `1796883386-88ec`, read mode `owner`.
  - Publish with `mcp__claude-artifacts__publish_files` (patch mode), passing slug + base_version. Only publish files actually used (hero-1/2 are not).

## 4. Files
| Path | What |
|---|---|
| `index.html` | Whole site: CSS, hash router, search, rendering, quiz, `STR` strings. |
| `data.json` | Built by `tools/build_data.py` from `research/*.json` + photos. |
| `credits.json` | Photo credits actually used. |
| `research/RESEARCH_BRIEF.md` | Brief + schema given to research subagents. |
| `research/<group>.json` | Raw research: stance-footwork, punches, combos-drills, conditioning-safety. |
| `img/<id>.jpg` 1200x800, `img/t/<id>.jpg` 480x320, `img/hero-N.jpg` 1920x900 | Photos. `img/credits-main.json` = photo credits. |
| `tools/build_data.py` | Merges research into data.json (master order, codes), makes thumbs, builds credits.json. Run after any research/photo change. |
| `PLAN.md` | Phased plan. |

## 5. Progress log
- 2026-12-08: read brief + BLUEPRINT; local repo; research brief; 4 research agents + 1 photo agent launched.
- Research done (19 entries). Technique reviewer: 23 fixes (lead-hook weight moves back to rear leg per England Boxing; 1-2 right shoulder shields chin; concussion guidance rewritten with UK grassroots guidelines; slip = outside slip first; units in cm; unsourced claims removed/softened). Unresolved: elbow-lockout warning only coach + general medical sources.
- Photos: 22 (13 Pexels, 9 Unsplash). Weaker: uppercut (posed), pivot/step/in-and-out (feet/ring shots), one-two(-three) show single punch. Hero = hero-3 (bag, Unsplash).
- Site: display names shortened in build script (long research names kept as aka). Search tuned (filler words dropped from index, exact alias bonus). Stance foot map: front foot forward, rear ~45° out, heel up; southpaw toggle mirrors it.
- Visual/UX reviewer: 13 fixes (header overlap 901–1060 px, foot-map labels on mobile, small red text uses --redt #f5473b for AA contrast, tap targets ≥40 px, filter counts per result, Escape closes menu, mobile 'Start here' link, more strings moved into STR). Added jump-to buttons on detail pages and disabled empty filters. Phase 1 published.
- UX ideas not done yet: Enter-opens-top-result hint, stacked credits table on mobile, drill of the day higher on mobile.

## 6. Design (Phase 1)
- Ground #0c0c0d, panels #151517/#1c1c1f, ink #f1efea, muted #a3a19b, rules #2b2b2f, one red #e3241b; green/amber only in solo-safety tags.
- Barlow Condensed 700/800 uppercase headlines + labels; Barlow body. Phosphor icons (regular + bold) from jsdelivr.
- Square corners, hairlines, no shadows. Gradients only as photo scrims.
- Signature: category codes (PN-06), "Round N" section headers on detail pages, drill cards with big time/reps, solo tags (Fine alone / Alone, with care / Needs a partner), beginner path (19 steps in 8 stages), drill of the day, stance foot map.
- Routes: #, #start, #all, #about, #<category key> (stance-guard footwork punches combinations drills conditioning safety), #<entry id>.

### Phase 2 design pass (2026-12-10), from the user's reference (`research/design-reference.jpg`: Knockout, Combat, Boxing Day-type templates; user wants the general style only)
- Italic Barlow Condensed 800 for h1/h2, card titles, stats, timers.
- Home hero: text left, photo in a slanted panel right (clip-path, from 52% at ≥901 px), red skewed slash on the panel edge, giant outline "ROUND 1" behind (STR.heroBig). Full-bleed dim photo under 900 px.
- Buttons and jump buttons skewed -10deg. Section labels get a short red skewed bar.
- Category tiles have photo backgrounds (class `pt` — NOT `ph`, which is Phosphor's icon-font class and garbles text).
- Detail band: giant outline entry number (e.g. 06) right, red skewed bar under the title.

## 7. Next
- Phase 2: films (jab, stance, 1-2, pivot first), design polish against the user's screenshot (ask for it), better photos for uppercut/pivot.
- Phase 3: Swedish language (add STR.sv + data.sv.json; the language select appears automatically when STR has 2+ languages), round timer, drill of the day page, compare techniques, rules/history.
