# human-writing-skills

A modular, research-backed skill library for coding and writing agents (Claude Code, Antigravity, Codex, and any agent that reads `SKILL.md` files). Its goal is simple: produce prose that reads like a specific, competent human wrote it, without collapsing different genres into one flat tone.

## Why a hub instead of one giant prompt

Putting academic writing, casual chat, fiction, UI copy, and technical walkthroughs inside one 2,000-line prompt makes models average those registers into lukewarm prose. Formal papers ban contractions; casual chat needs them. Creative scenes rely on subtext and pacing; workplace emails put the ask in the first two lines.

This repository uses a single top-level router ([SKILL.md](SKILL.md)) that pairs one master human-prose foundation (`human-writing`) with the exact domain skill needed for the task, loading heavy references only on demand.

## What makes this different from word-ban lists

A ban list removes obvious buzzwords and leaves a shorter vague paragraph. Research backs this up:

- **Russell, Karpinska & Iyyer (*ACL* 2025)** found that five frequent ChatGPT users spotted AI-written articles with **299/300 accuracy**, even after paraphrasing and humanization passes. Word swapping fails because readers spot predictable framing, missing stakes, and wrong register.
- **Reinhart et al. (*PNAS* 2025)** measured LLMs across Douglas Biber's 66 linguistic features and found RLHF-tuned models collapse into a single noun-heavy, information-dense default across every genre, using **2x to 5x** more present participial clauses (`..., highlighting its importance`) and **1.5x to 2x** more nominalizations than humans.
- **Kobak et al. (*Science Advances* 2025)**, **Juzek & Ward (*COLING* 2025)**, and **Liang et al. (Stanford 2024)** traced excess style words (`delve`, `meticulous` at ~34.7x surge, `intricate`, `commendable`, `underscore`) directly to RLHF preference tuning.
- **Chakrabarty et al. (*ACM CHI* 2024)** showed professional writers rejected LLM stories **3x to 10x** more often for two structural flaws: poverty of subtext and ornamental adjectives that do no story work.
- **Biber (1988), Chafe (1994), Grice (1975), and Clark (1996)** explain how real human speech and informal prose work: involved grammar (`that`-deletions, contractions, private mental-state verbs), short intonation units, ellipsis over shared common ground, and implicature.

Every skill in this library combines **generative human craft** (Williams topic/stress flow, Provost sentence rhythm, McEnerney reader value, Graham/Zinsser clarity, corpus-verified human syntax) with **surgical de-AI cleanup** while protecting real human habits from false-positive stripping.

## Before and after

### Non-fiction essay (`human-writing` + `academic-professional`)

| Without skills (default LLM) | With skills loaded |
| :--- | :--- |
| In today's fast-paced academic landscape, student side projects often serve as a pivotal bridge between classroom theory and real-world engineering. However, despite their initial momentum, most of these initiatives quietly fade away after the final presentation, underscoring a broader challenge in project-based learning. Ultimately, sustaining a project isn't just about technical skill — it's about long-term ownership. | Most university side projects die the Monday after demo day. During the semester, a grade forces four students into the same room at 2 a.m. to wire loose sensors and patch broken routes long enough for a five-minute presentation. Once the rubric gets signed, that pressure vanishes. The survivors almost always share one trait: someone outside the team actually complains when the app breaks. |

### Creative scene (`human-writing` + `creative-narrative`)

| Without skills (default LLM) | With skills loaded |
| :--- | :--- |
| Cold dread pooled in his stomach, and he let out a breath he didn't know he was holding. Hours of meticulous soldering, late-night debugging, and careful testing had vanished in a single devastating instant. The air was thick with unspoken tension as his lab partner approached, her eyes widening in shock. Yet without skipping a beat, a silent understanding passed between them. | The lab smelled like burnt epoxy before Bilal even pulled his finger off the power switch. A thin gray thread curled off the voltage regulator and drifted toward the ceiling vent. The demo slot opened in eight minutes. His partner walked back from the water cooler with two paper cups, looked at the blackened chip and the sealed spare board beside it, and set both cups on the far edge of the bench. "Hand me the hot-air gun," she said. |

## Skills included

| Skill | Purpose | Key references |
| :--- | :--- | :--- |
| **[`writing`](SKILL.md)** | Unified hub that auto-routes every writing request | Routes to all 9 active skills |
| **[`human-writing`](skills/human-writing/SKILL.md)** | Master foundation: generative craft + 20-pattern de-AI cleanup (absorbs `humanizer` v4.0.0) | `natural-craft.md`, `research-evidence.md`, `banned-list.md`, `wikipedia-tells.md`, `practice-drills.md` |
| **[`academic-professional`](skills/academic-professional/SKILL.md)** | Academic papers, research prose, L2-to-native fluency, BLUF workplace emails, proposals, complaint letters | `collocations-and-grammar.md` |
| **[`creative-narrative`](skills/creative-narrative/SKILL.md)** | Fiction, scene engines (Goal/Conflict/Stakes/Disaster), 25/50/25 pacing, subtext, tagless dialogue, AI cliché purge | `reporting-verbs.md` |
| **[`editor`](skills/editor/SKILL.md)** | Inline `[bracket]` Edit Mode, Magazine Editorial Mode (Ross/Shawn/Hayes), and voice-preserving Rewrite Mode | `orwell.md`, `magazine-editor.md`, `reader-triggers.md`, `cliches.md`, `word-choices.md`, `examples.md` |
| **[`human-voice`](skills/human-voice/SKILL.md)** | Casual conversation, texts, and DMs grounded in Biber, Chafe, Clark, and Grice | Built-in tone temperature guide |
| **[`essay-openings`](skills/essay-openings/SKILL.md)** | Analytical and literary essay introductions (English & Urdu *tamheed*), Gordon Harvey's motive, UNC hooks | Built-in critique rubric |
| **[`personal-statement`](skills/personal-statement/SKILL.md)** | 5-stage SOP, personal statement, and motivation letter workflow | `frameworks.md`, `discipline.md`, `examples.md`, `post-templates.md` |
| **[`technical-deep-dive-voice`](skills/technical-deep-dive-voice/SKILL.md)** | Conversational long-form engineering walkthroughs (thinking out loud with grounding analogies) | Built-in worked example |
| **[`better-writing`](skills/better-writing/SKILL.md)** | UI microcopy: verb-first buttons, actionable errors, empty states, confirmations, i18n-safe strings | `patterns.md`, `reporting.md` |
| **[`humanizer`](skills/humanizer/SKILL.md)** | Lightweight compatibility alias pointing to `human-writing` | `LICENSE` (MIT) |

## Installation

### Option 1: Install script (Claude Code, Antigravity, or custom directory)

```bash
git clone https://github.com/Kio-pon/human-writing-skills.git
cd human-writing-skills
./install.sh
```

By default, `./install.sh` copies or links the hub into `~/.claude/skills/writing` and `~/.agents/skills/writing` if those parent folders exist. Pass `--target /path/to/skills/writing` to install anywhere else.

### Option 2: Direct clone into your agent's skills folder

```bash
# Claude Code
git clone https://github.com/Kio-pon/human-writing-skills.git ~/.claude/skills/writing

# Generic / shared agents folder
git clone https://github.com/Kio-pon/human-writing-skills.git ~/.agents/skills/writing
```

Because `SKILL.md` sits at the repo root and references every sub-skill via relative `skills/<name>/SKILL.md` paths, cloning directly into a skill directory works with zero path edits.

## Usage examples

Once installed, ask your agent naturally. The hub loads the matching sub-skills automatically:

- *"Rewrite this README so it sounds like a person wrote it."* -> loads `human-writing`
- *"Polish this email to my advisor using BLUF and fix any unnatural phrasing."* -> loads `human-writing` + `academic-professional`
- *"Revise this chapter opening for pacing, subtext, and distinct dialogue."* -> loads `human-writing` + `creative-narrative`
- *"Give me magazine-editor notes on this essay before I rewrite it."* -> loads `editor` + `human-writing`
- *"Draft a casual Slack reply about the deployment delay."* -> loads `human-voice`
- *"Audit the error messages and confirmation dialogs in `src/components/`."* -> loads `better-writing`

## Repository structure

```text
human-writing-skills/
├── SKILL.md                  # Unified hub router
├── install.sh                # Installer for Claude Code, Antigravity, or custom paths
├── scripts/validate.py       # Frontmatter, link, and portability validator
├── CREDITS.md                # Upstream licenses and cited research
├── LICENSE                   # MIT License
└── skills/
    ├── human-writing/        # Master foundation + 5 craft/research references
    ├── academic-professional/# Academic, L2-to-native, workplace emails + collocations ref
    ├── creative-narrative/   # Fiction craft, subtext, pacing + reporting verbs ref
    ├── editor/               # Edit / Editorial / Rewrite modes + 6 references
    ├── human-voice/          # Spoken linguistics casual voice
    ├── essay-openings/       # Analytical & literary essay intros (English & Urdu)
    ├── personal-statement/   # 5-stage SOP/PS workflow + 4 references
    ├── technical-deep-dive-voice/
    ├── better-writing/       # UI microcopy & i18n-safe strings
    └── humanizer/            # Compatibility alias -> human-writing
```

## Validation

Run the included validator after editing any skill or reference file:

```bash
python3 scripts/validate.py
```

It checks YAML frontmatter, internal links across all markdown files, hardcoded home paths, and personal data hygiene.

## License

MIT License. See [LICENSE](LICENSE) and [CREDITS.md](CREDITS.md).
