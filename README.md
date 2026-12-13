# human-writing-skills

Writing skills for Claude Code, Antigravity, Codex, and any agent that reads `SKILL.md` files.

One giant prompt tries to handle academic papers, casual texts, fiction, and UI buttons at once, so everything comes out sounding the same. This repo splits them into focused skills behind a single router ([SKILL.md](SKILL.md)). Your agent loads only what fits the task.

## Install

Clone directly into your agent's skills folder:

```bash
# Claude Code
git clone https://github.com/Kio-pon/human-writing-skills.git ~/.claude/skills/writing

# Shared agents folder (Antigravity / multi-agent)
git clone https://github.com/Kio-pon/human-writing-skills.git ~/.agents/skills/writing
```

Or clone anywhere and run `./install.sh` (pass `--target /your/path` or `--copy` if you do not want symlinks).

## Skills

| Skill | Use it for |
| :--- | :--- |
| **[`writing`](SKILL.md)** | Main router. Picks the right skill automatically. |
| **[`human-writing`](skills/human-writing/SKILL.md)** | Core prose craft, rhythm, specificity, and cleanup. Includes [research notes](skills/human-writing/references/research-evidence.md) and [practice drills](skills/human-writing/references/practice-drills.md). |
| **[`academic-professional`](skills/academic-professional/SKILL.md)** | Papers, research reports, L2-to-native collocations, workplace emails, proposals, and complaint letters. |
| **[`creative-narrative`](skills/creative-narrative/SKILL.md)** | Fiction scenes, pacing, subtext, sensory description, and dialogue. |
| **[`editor`](skills/editor/SKILL.md)** | Inline copy-editing, magazine-editor structural notes, and voice-preserving rewrites. |
| **[`human-voice`](skills/human-voice/SKILL.md)** | Casual messages, DMs, and relaxed conversation. |
| **[`essay-openings`](skills/essay-openings/SKILL.md)** | Essay introductions in English and Urdu. |
| **[`personal-statement`](skills/personal-statement/SKILL.md)** | Statements of purpose, admissions essays, and motivation letters. |
| **[`technical-deep-dive-voice`](skills/technical-deep-dive-voice/SKILL.md)** | Conversational long-form engineering walkthroughs. |
| **[`better-writing`](skills/better-writing/SKILL.md)** | UI copy: buttons, errors, empty states, confirmations, and i18n strings. |
| **[`humanizer`](skills/humanizer/SKILL.md)** | Compatibility alias that points to `human-writing`. |

## Quick example

**Without skills:**
> In today's fast-paced academic landscape, student side projects often serve as a pivotal bridge between classroom theory and real-world engineering. Ultimately, sustaining a project isn't just about technical skill — it's about long-term ownership.

**With `human-writing` + `academic-professional`:**
> Most university side projects die the Monday after demo day. During the semester, a grade forces four students into one room at 2 a.m. to wire loose sensors and patch broken routes. Once the rubric gets signed, that pressure vanishes. The few projects that survive usually have one user outside the team who actually complains when the app breaks.

## How to use it

Just ask naturally once installed:

- "Rewrite this README so it sounds natural."
- "Tighten this email to my professor and put the ask up front."
- "Edit this essay with inline notes, keep my voice."
- "Revise this chapter opening for pacing and subtext."
- "Review the error messages in `src/components/`."

## Validate edits

If you edit or add a skill, check frontmatter and links with:

```bash
python3 scripts/validate.py
```

## License

MIT License. See [LICENSE](LICENSE) and [CREDITS.md](CREDITS.md) for upstream attributions and cited linguistics papers.
