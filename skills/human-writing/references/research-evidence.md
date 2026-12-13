# Research evidence: how humans write and speak vs. LLMs

This reference distills peer-reviewed NLP, corpus linguistics, and psycholinguistics studies into actionable writing rules. Load it when calibrating register, diagnosing subtle AI-sounding prose that survived surface word swaps, or defending editorial decisions with empirical evidence.

## 1. Empirical LLM vs. human prose studies (2024 to 2026)

### Reinhart et al. (*PNAS*, 2025) — "Do LLMs write like humans? Variation in grammatical and rhetorical styles"
- **Method:** Applied Douglas Biber's 66-feature multidimensional linguistic tagset across parallel corpora of human writing and instruction-tuned vs. base LLMs (GPT-4o, Llama 3) across academic prose, fiction, and scripts.
- **Findings:**
  - Instruction-tuned (RLHF) models diverge far more from human style than raw base models.
  - Chat-aligned LLMs collapse stylistic variation into a single **noun-heavy, information-dense, academic-adjacent default**, even when explicitly prompted to write casually, dramatically, or as spoken dialogue.
  - **Present participial clauses** appeared at **2x to 5x** human rates (`"Name, leaning on his agility, dances around..."`, `"..., highlighting its importance"`).
  - **Nominalizations** appeared at **1.5x to 2x** human rates.
- **Rule derived:** Actively pull register away from the RLHF noun-dense median. Unpack nominalizations into finite verbs and cut trailing `, -ing` clauses.

### Russell, Karpinska & Iyyer (*ACL*, 2025) — "People who frequently use ChatGPT for writing tasks are accurate and robust detectors of AI-generated text"
- **Method:** Tested frequent LLM users against automated AI detectors on 300 non-fiction English articles (GPT-4o, Claude, o1), including texts processed with paraphrasing and humanization prompts.
- **Findings:**
  - A majority vote of 5 frequent human users misclassified only **1 out of 300** articles, beating automated detectors and remaining accurate even after surface paraphrasing.
  - Expert readers did not rely solely on vocabulary lists. They detected deeper structural and pragmatic defects: predictable nuance, unearned formality, shallow originality, over-tidied framing, and missing human stake.
- **Rule derived:** Synonym swapping and "humanizer" paraphrasing fail against attentive human readers. Fix structure, specificity, register alignment, common ground, and point of view instead of patching isolated words.

### Kobak et al. (*Science Advances*, 2025) — "Delving into LLM-assisted writing in biomedical publications through excess vocabulary"
- **Method:** Tracked vocabulary across 15 million PubMed abstracts (2010 to 2024).
- **Findings:** At least **13.5%** of 2024 biomedical abstracts carried quantitative excess-vocabulary signatures of LLM assistance (up to 40% in some subfields), producing a sharper shift in scientific style words than COVID-19.
- **Rule derived:** Excess style words (`delve`, `intricate`, `underscore`, `showcase`, `pivotal`, `crucial`) act as statistical beacons in academic and technical prose.

### Juzek & Ward (*COLING*, 2025) — "Why Does ChatGPT 'Delve' So Much?"
- **Method:** Compared base models against preference-aligned models to isolate the cause of lexical overrepresentation.
- **Findings:** Overrepresented "AI words" do not come mainly from pretraining data or model architecture. They come from **RLHF preference tuning**, where human raters reward transitions and verbs that look polished, elevated, and "smart" on a quick skim.
- **Rule derived:** Distrust your first instinct for a "sophisticated" verb or transition. Plain verbs (`study`, `check`, `show`, `use`) beat RLHF prestige verbs (`delve into`, `underscore`, `showcase`, `utilize`).

### Liang et al. (Stanford, 2024/2025) — "Monitoring AI-Modified Content at Scale" & "Mapping the Increasing Use of LLMs in Scientific Papers"
- **Method:** Population-level statistical tracking of adjective and adverb spikes across conference peer reviews and scientific preprints.
- **Findings:** Massive post-2022 surges in evaluative prestige adjectives: `meticulous` (~34.7x increase), `intricate`, `commendable`, `notable`, `versatile`, `noteworthy`, `invaluable`, `pivotal`, `potent`, `cogent`, `laudable`, `lucid`, `appreciable`, `methodical`, `adaptable`, `admirable`, `proficient`, `intriguing`, `thoughtful`, `exceptional`.
- **Rule derived:** Never praise a method, paper, or system with evaluative prestige adjectives (`a meticulous, commendable, and cogent analysis`). State what the method actually measured or proved.

### Chakrabarty et al. (*ACM CHI*, 2024) — "Art or Artifice? Large Language Models and the False Promise of Creativity"
- **Method:** Evaluated 48 short stories (12 by professional authors, 36 by top LLMs) using the Torrance Test of Creative Writing (TTCW): 14 binary expert tests across Fluency, Flexibility, Originality, and Elaboration.
- **Findings:**
  - LLM stories passed **3x to 10x fewer** expert criteria than professional human stories.
  - Core failure modes: **poverty of subtext** (explicitly explaining emotional resolutions and themes aloud), **superficial elaboration** (ornamental adjectives that pad length without advancing character or theme), and **high-probability tropes**.
  - LLMs also failed as automated judges of creativity (zero positive correlation with professional writers).
- **Rule derived:** Leave emotional conclusions and themes unstated so the reader connects the dots. Cut decorative elaboration that does no narrative work.

## 2. How humans actually speak and calibrate register (Linguistics)

### Douglas Biber (1988) — *Variation Across Speech and Writing* (Dimension 1: Involved vs. Informational)
Biber proved speech and writing sit along a continuous spectrum defined by **communicative purpose** and **production constraints**, not just medium.

| Involved Production (speech, DMs, personal notes, lively essays) | Informational Production (papers, specs, formal reports) |
| :--- | :--- |
| 1st and 2nd person pronouns (`I`, `you`, `we`) | High noun density |
| Private mental-state verbs (`think`, `know`, `guess`, `figure`, `assume`) | Post-modifying prepositional phrases |
| Contractions (`don't`, `it's`, `you've`) | Attributive adjectives (precise, technical) |
| Present tense and direct questions | Higher lexical variety (precise domain nouns) |
| **`that`-deletions** (*"I think it broke"* vs. *"I think that it broke"*) | Explicit subordinating conjunctions |
| **Stranded prepositions** (*"the tool I built it with"*) | Formal clause integration |

- **Why LLMs fail here:** RLHF drags *involved* writing (chat, blogs, personal emails, dialogue) toward the *informational* pole. Explicitly shifting features along Biber Dimension 1 fixes register mismatch immediately.

### Wallace Chafe (1982, 1994) — Intonation Units and Fragmentation vs. Integration
- Spoken thought arrives in short **intonation units** (4 to 7 word bursts, one focus of consciousness per breath), chained loosely with coordinating conjunctions (`and`, `so`, `but`) rather than tightly nested subordinate clauses.
- Writing allows *integration* (packing ideas into nested clauses), while natural speech and conversational prose favor *fragmentation* and direct **involvement** with the listener.

### H.P. Grice (1975) — Cooperative Principle and Conversational Implicature
- Human speakers obey four maxims (Quality, Quantity, Relation, Manner) and routinely **flout** them on purpose to trigger **implicature** (unstated meaning, understatement, dry humor, polite deflection).
- **Why LLMs sound flat:** LLMs over-comply with literal explicitness. They explain the implication, spell out the moral, and remove ambiguity. Trusting the reader to infer an unstated conclusion is one of the strongest human signals in both conversation and fiction.

### Herbert Clark (1996) — *Using Language* (Common Ground, Ellipsis, and Self-Repair)
- Human communication is a **joint action** anchored in **common ground** (mutual knowledge and shared history between speaker and listener).
- Because humans track common ground, they use **ellipsis** (omitting shared context: *"Same timeout bug as Tuesday."*, *"Coffee?" "Sure."*) and occasional **self-repair** (pivoting mid-thought for clarity: *"Run the staging script, actually wait, pull main first"*).
- **Why LLMs sound like a broadcaster:** Models treat every turn as a standalone broadcast to a stranger, recapping shared history and delivering pre-packaged monologues. Respect common ground: skip background the reader already knows.
