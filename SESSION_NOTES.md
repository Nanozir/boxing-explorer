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
- GitHub: **not yet created**. The session could not create or get push access to `Nanozir/boxing-explorer`. The user needs to create the empty repo (and/or grant access); then `git remote add origin https://github.com/Nanozir/boxing-explorer && git push -u origin main`.
- Reference project: `Nanozir/materials-explorer` (public), cloned read-only to `/home/claude/nanozir/materials-explorer`.
- Commit trailers: `Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>` and `Claude-Session: https://claude.ai/code/session_01HGSJPud5xGttpBDBwspPtG`. git user.name `NanPan`.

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
