# Natural human craft: generative principles

Deleting AI buzzwords only stops prose from sounding broken. Making prose sound genuinely human requires building sentences and paragraphs the way skilled human writers actually think.

## 1. Reader value before writer ego (Larry McEnerney)

Most people learn to write in school, where the reader (a teacher) is paid to read and the writer's job is to prove they did the work. Real-world readers owe you nothing.

- **Writing is not sharing what you know. Writing is changing what the reader thinks or giving them what they need.**
- Open by naming a real tension, instability, cost, or question the reader cares about.
- Do not narrate your process ("First I searched X, then I looked at Y") unless the reader specifically asked for a methodology log.
- Cut every sentence whose only job is proving thoroughness.

## 2. Characters, actions, topic, and stress (Joseph Williams)

From *Style: Lessons in Clarity and Grace*. Every clear sentence aligns its grammar with the physical story it tells and its position with the reader's expectations.

| Sentence slot | Grammar | Story role | Information role |
| :--- | :--- | :--- | :--- |
| **Beginning (Topic)** | Subject | Main character / actor | Old, familiar context from prior sentence |
| **Middle** | Main verb | Crucial action | Movement |
| **End (Stress)** | Object / final clause | Outcome / payoff | New, complex, or most important point |

### Practical fixes
- **Unpack nominalizations:** LLMs produce 1.5x to 2x more nominalizations than humans (Reinhart et al., *PNAS* 2025). Find abstract nouns ending in `-tion`, `-ment`, `-ance`, `-ity` paired with empty verbs (`conduct`, `make`, `provide`, `achieve`, `perform`), and restore the real verb.
  - Weak: *"The committee's evaluation of the proposal led to a rejection."*
  - Strong: *"The committee evaluated the proposal and rejected it."*
- **Link old to new for invisible cohesion:** If Sentence 1 ends on concept B, start Sentence 2 with concept B (familiar) and end on concept C (new). When old-to-new links work, you rarely need clunky transitions like `Furthermore,` or `Additionally,`.
- **Protect the stress position:** The reader's mental voice rises and lands on the last few words before a period. Never bury the punchline mid-sentence and trail off with a weak time phrase or qualifier.
  - Weak: *"The server crashed and wiped twelve hours of telemetry during the routine update on Tuesday."*
  - Strong: *"During Tuesday's routine update, the server crashed and wiped twelve hours of telemetry."*

## 3. Rhythm, burstiness, and prose music (Gary Provost)

Even silent readers hear prose in their inner ear. Uniform sentence length (the AI default of 15 to 20 words per sentence) puts that ear to sleep.

- **Short sentences (4 to 8 words):** State hard facts, deliver conclusions, sharpen conflict, or jolt attention after a complex explanation.
- **Medium sentences (12 to 20 words):** Carry steady narrative, steps, and clear transitions.
- **Long sentences (25 to 40 words):** Build momentum, connect cause and qualification, or immerse the reader in description before landing a short payoff sentence right after.
- **Asymmetry is human:** Real paragraphs vary in length. A two-sentence paragraph after a six-sentence paragraph feels natural; five identical four-sentence paragraphs feel templated.
- **The breath test:** Read a paragraph aloud. If every sentence takes the exact same breath, merge two short ones or split a medium one.

## 4. Write like a smart human talks (Paul Graham + William Zinsser)

- **Drop the writing costume:** People stiffen up the second they open a blank doc and use phrases they would never say out loud to a smart colleague. Say it plainly first, then tighten it.
- **Frictionless clarity:** Complex vocabulary hides weak thinking. If you cannot explain an idea in everyday verbs and concrete nouns, check whether you actually understand the claim.
- **Clutter is the enemy:** Every word that does no work dilutes the words around it. Cut empty intensifiers (`extremely`, `incredibly`), redundant pairs (`past history`, `end result`, `advance planning`, `basic fundamentals`), and throat-clearing openers.
- **Keep personality where it fits:** Humanity is not sloppiness. It is a clear point of view, concrete observation, occasional understatement, and willingness to commit to a claim.

## 5. What corpus linguistics proves about human vs. LLM prose

From Reinhart et al. (*PNAS* 2025, 66 Biber linguistic features across parallel corpora), Kobak et al. (*Science Advances* 2025), and WikiProject AI Cleanup:

1. **Instruction tuning flattens register:** Chat-tuned models drift toward formal, noun-dense, brochure-like prose even when asked to write fiction, scripts, or casual notes. You must actively pull register toward the actual audience.
2. **Present participial clauses are 2x to 5x higher in LLMs:** Cutting trailing `, -ing` commentary clauses and participial openers (`"Building on this foundation, ..."`) immediately shifts prose back into human distributions.
3. **Human prose tolerates plain verbs and slight looseness:** Humans write `is`, `are`, `has`, `there is`, `wrote`, `used`, `in order to`, `the fact that`, and repeat the exact noun across sentences. Over-polishing those away makes prose *more* machine-like, not less.
4. **Specificity beats stylistic tricks:** Adding one real detail (a measurement, a date, a named constraint, a concrete failure mode, an honest limitation) does more to humanize a paragraph than swapping twenty synonyms.

## 6. Natural English collocations and L2-to-native fluency

Grammar alone does not make prose sound native. Unnatural word pairings force readers to pause and decode.

- **Respect collocations:** `seek medical attention` (not look for medical attention), `respond to treatment` (not answer to treatment), `buy time` (not purchase time), `give a presentation` (not make a presentation), `greatly affect` (not strongly affect), `heavy rain` (not strong rain).
- **Avoid textbook L2 crutches:**
  - Cut `"As for X,"` as a topic switch. Just state the contrast directly (*"Incidence was high in cities and moderate in towns."*).
  - Reserve `"Not only A, but also B"` strictly for genuine surprise (where A is expected and B is unexpected). Never use it as a fancy `"and"`.
  - Never drop `"On the other hand,"` standalone without `"On the one hand,"`. Use `"However,"`, `"Although"`, or a plain `"But"`.
- **Direct English structure:** Start informative paragraphs with the main point (broad-to-narrow topic sentence), then support it. Do not hide the point at the end after long throat-clearing.
