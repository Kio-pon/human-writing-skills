---
name: writing
description: >-
  Unified master hub for natural, human-sounding writing across every domain: stripping AI tells
  and slop, drafting human prose, academic papers and formal L2-to-native polish, workplace emails
  and proposals, creative fiction and narrative craft, copy-editing and magazine editorial notes,
  casual conversational voice, essay openings (English/Urdu), personal statements/SOPs, technical
  deep-dives, UI microcopy, and writing coaching/drills.
---

# Writing, Editing & Voice Hub

This is a **unified hub skill** compatible with **Claude Code**, **Antigravity**, and any agent supporting `SKILL.md` folders.
When this skill is triggered, **automatically load and follow every required sub-skill** for the user's task. Do not ask the user which sub-skill to pick unless the intent is genuinely ambiguous.

## Execution Protocol

1. **Match the task** against the routing table below (most tasks load `human-writing` as the foundation plus one domain sub-skill).
2. **Read all matched `SKILL.md` files immediately** from `skills/<skill>/SKILL.md` (relative to this hub file) before drafting or editing.
3. **Load references on demand** (do not dump unused references into context; load them when the task calls for research evidence, collocations, reporting verbs, deep ban lists, Orwell/magazine-editor passes, or coaching drills).
4. **Respect overrides:**
   - If the user provides a **writing sample**, match its voice, cadence, and punctuation above generic defaults.
   - If the user invokes `technical-deep-dive-voice`, its long, conversational walkthrough style intentionally overrides minimal-prose defaults.
   - For **graded academic coursework**, coach and critique first unless the user explicitly asks you to write or rewrite it.

## Automatic Task Routing

| Task / Intent | Auto-Load Sub-Skills |
| :--- | :--- |
| Draft natural human prose or de-AI any text (articles, docs, READMEs, posts, reports, PRs) | `skills/human-writing/SKILL.md` |
| Write or polish academic papers, research reports, formal essays, workplace emails, proposals, or complaint letters | `skills/human-writing/SKILL.md` + `skills/academic-professional/SKILL.md` |
| Write or revise creative fiction, stories, descriptive prose, dialogue, scenes, or narrative pacing | `skills/human-writing/SKILL.md` + `skills/creative-narrative/SKILL.md` |
| Copy-edit prose with inline flags, rewrite preserving voice, or give magazine-editor structural notes | `skills/editor/SKILL.md` + `skills/human-writing/SKILL.md` |
| Casual, natural conversational voice (texts, DMs, relaxed chat, non-robotic replies) | `skills/human-voice/SKILL.md` |
| Write or critique an essay introduction, opening paragraph, or Urdu *tamheed* | `skills/essay-openings/SKILL.md` + `skills/human-writing/SKILL.md` |
| Write, structure, or polish a personal statement, SOP, motivation letter, or self-introduction | `skills/personal-statement/SKILL.md` + `skills/human-writing/SKILL.md` + `skills/editor/SKILL.md` |
| Write a long-form conversational technical deep-dive report | `skills/technical-deep-dive-voice/SKILL.md` |
| Write or review UI labels, buttons, errors, empty states, confirmations, and i18n microcopy | `skills/better-writing/SKILL.md` |
| Coach the user on improving their own writing skills (habits, exercises, drills, reading plan) | `skills/human-writing/SKILL.md` + `skills/human-writing/references/practice-drills.md` |

## Full Sub-Skill Catalog (9 active skills + 1 alias)

1. **`human-writing`** *(Master Foundation — absorbs `humanizer` v4.0.0)*
   - Generative human craft (Williams topic/stress flow, Provost sentence rhythm, McEnerney reader value, Graham/Zinsser clarity, Biber register calibration, corpus-verified human syntax) + complete subtractive de-AI surgical cleanup.
   - Path: `skills/human-writing/SKILL.md`
   - References: `natural-craft.md`, `research-evidence.md`, `banned-list.md`, `wikipedia-tells.md`, `practice-drills.md`

2. **`academic-professional`** *(Formal Academic, Research, L2-to-Native, & Workplace Emails)*
   - Topic-focus paragraphs, zero-contraction academic register, L2-to-native collocations & grammar precision, BLUF workplace emails, proposals, and complaint/action letters.
   - Path: `skills/academic-professional/SKILL.md`
   - References: `collocations-and-grammar.md`

3. **`creative-narrative`** *(Fiction, Storytelling, Dialogue, Description, & Pacing)*
   - Scene engine (2x4 Goal/Conflict/Stakes/Disaster), `25%/50%/25%` fractal pacing, Chakrabarty *CHI* 2024 subtext rules, sensory-memory triggers, POV-filtered description, tagless dialogue, reporting verbs, AI fiction cliché purge, and revision passes.
   - Path: `skills/creative-narrative/SKILL.md`
   - References: `reporting-verbs.md`

4. **`editor`** *(Copy-Editing & Magazine Editorial Critique)*
   - Three modes: inline `[bracket]` Edit Mode, Harold Ross/William Shawn/Harold Hayes Editorial Mode, and voice-preserving Rewrite Mode, harmonized with `human-writing`.
   - Path: `skills/editor/SKILL.md`
   - References: `orwell.md`, `magazine-editor.md`, `reader-triggers.md`, `cliches.md`, `word-choices.md`, `examples.md`

5. **`human-voice`** *(Casual Conversational Voice)*
   - Spoken-linguistics register (Biber involved features, Chafe intonation units, Clark common ground and ellipsis, Gricean implicature), contractions, direct opinions, and zero chatbot applause.
   - Path: `skills/human-voice/SKILL.md`

6. **`essay-openings`** *(Essay Introductions & Literary Openings)*
   - Gordon Harvey's motive, UNC hooks, funnel build order, Urdu *sher* integration, and graded-work tutoring guardrails.
   - Path: `skills/essay-openings/SKILL.md`

7. **`personal-statement`** *(Admissions SOPs, Personal Statements, & Motivation Letters)*
   - 5-stage Gather-Plan-Write-Polish-Iterate workflow with discipline-specific guides and bilingual handling.
   - Path: `skills/personal-statement/SKILL.md`

8. **`technical-deep-dive-voice`** *(Conversational Long-Form Technical Style)*
   - Thinking-out-loud engineering walkthroughs with analogies, callbacks, long-then-short rhythm, and warm technical personality.
   - Path: `skills/technical-deep-dive-voice/SKILL.md`

9. **`better-writing`** *(UI Microcopy & Product Copy)*
   - Interface labels, verb-first buttons, actionable errors, empty states, destructive confirmations, and locale-safe i18n strings.
   - Path: `skills/better-writing/SKILL.md`

- **`humanizer`** *(Compatibility Alias)* — Redirects cleanly to `skills/human-writing/SKILL.md` so legacy invocations work with zero duplicated rules.
  - Path: `skills/humanizer/SKILL.md`
