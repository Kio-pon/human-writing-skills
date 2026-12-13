# Catalogue of tells, with real examples

Condensed from [Wikipedia:Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). Examples are real Wikipedia revisions that editors flagged as machine-written. Read them to calibrate; they are what to avoid, not what to imitate.

## Content-level

### Significance padding
> The Statistical Institute of Catalonia was officially established in 1989, **marking a pivotal moment** in the evolution of regional statistics in Spain. The founding **represented a significant shift** toward regional statistical independence… This initiative **was part of a broader movement** across Spain.

> This etymology **highlights the enduring legacy** of the community's resistance and **the transformative power of unity** in shaping its identity.

Even for etymologies and population counts, the model reaches for legacy. Note the hedge-then-puff move: "Though it saw only limited application, it contributes to the broader history of early aviation engineering."

Biology-specific variant: over-connecting a species to "the broader ecosystem," and belaboring conservation status even when none exists — "there is no specific conservation assessment… However, the general health of the lake ecosystem is crucial for the survival of this species."

### Canned emphasis on notability and coverage
The model argues its subject deserves attention by describing the *sources*:
> The subject has been **profiled in multiple high-quality, independent, and widely-read outlets**… These sources provide **significant, substantial, secondary coverage**, not trivial mentions.

> She was **featured in** Vogue, Wired, Toronto Star, and **other prominent media outlets**.

> The mall **maintains a strong digital presence**, particularly on Instagram.

"Maintains an active social media presence" is near-uniquely a machine phrase.

### Superficial analysis (the participle tail)
> …the population stood at 56,998, **creating a lively community within its borders**. Douera enjoys close proximity to Algiers, **further enhancing its significance as a dynamic hub of activity and culture**.

> The station has supported passenger and express trains, **contributing to the socio-economic development of the region**… **reflecting its continued relevance in the regional and national transportation landscape**.

> Citrus blossom motifs **celebrate the area's agricultural roots**… The color palette **resonates with the region's natural beauty**… These colors **evoke enduring faith and resilience**.

With web search available, models now attach these inventions to real names — "Roger Ebert highlighted the lasting influence" — regardless of whether the source says anything close. That is fabrication, not style.

### Promotional tone
> **Nestled** within the **breathtaking** region of Gonder, Alamata **stands as a vibrant town with a rich cultural heritage**… **offers visitors a fascinating glimpse into the diverse tapestry** of Ethiopia.

> TTDC **acts as the gateway** to Tamil Nadu's **diverse attractions**, seamlessly connecting the beginning and end of **every traveller's journey**.

> Smooth, uninterrupted surfaces and a pronounced A-line **accentuate the vehicle's overall length**, while a sleek, low tail **imparts a sense of refined dynamism**.

Newer models are subtler — they avoid "the best" but keep the press-release cadence.

### Vague attribution
> Due to its unique characteristics, the river is of interest to **researchers and conservationists**.

> The confederacy is **described in scholarship** as a shifting coalition… **modern researchers treat** it as a fluid formation.

> **Toy industry publications such as** The Toy Insider and Mojo Nation have presented… [two sources cited, "such as" implying many]

Two patterns: an unnamed authority, and "such as" before a list that is actually exhaustive.

### The challenges section
> **Despite its industrial and residential prosperity, Korattur faces challenges** typical of urban areas, including… With its **strategic location and ongoing initiatives**, Korattur **continues to thrive**.

> **Despite their promising applications, pyroelectric materials face several challenges**… **Despite these challenges**, their versatility **positions them as critical components** for sustainable energy solutions.

The formula: concede, list generically, reassure. Sections titled "Challenges and Future Directions," "Future Outlook," "Challenges and Legacy." Note the tell is the formula, not the mention of difficulty.

### Defining the title as a thing
> **Catchment area (health) refers to** the geographic area from which a facility draws patients.

> **The "List of songs about Mexico" is a curated compilation** of musical works…

The model treats its own heading as a proper noun. Also the "refers to" dodge around `is`.

### "Awards and recognition"
Headers of the shape "X and Y" — especially "Awards and recognition," "Legacy and impact," "Challenges and opportunities."

## Language-level

### Vocabulary by era
- 2023–mid-2024 (GPT-4): additionally, boasts, bolstered, crucial, delve, emphasizing, enduring, garner, intricate, interplay, key, landscape, meticulous, pivotal, underscore, tapestry, testament, valuable, vibrant
- mid-2024–mid-2025 (GPT-4o): align with, bolstered, crucial, emphasizing, enhance, enduring, fostering, highlighting, pivotal, showcasing, underscore, vibrant
- mid-2025 on (GPT-5): emphasizing, enhance, highlighting, showcasing, plus the notability-coverage vocabulary above

Grok has its own: causal, empirical, correlate, underscore. Take the lists literally — synonyms of an overused word are not themselves overused, and context matters ("underscore" as a typographic mark is fine).

### Copula avoidance
> is → **serves as, stands as, functions as, operates as, represents, marks**
> has → **features, offers, boasts, maintains, houses**
> was a candidate → **ventured into politics as a candidate**
> was → **began his career as, holds the distinction of being**

Real diffs where an AI copyedit made human text worse:
> "Gallery 825, which was purchased in 1958, **is** LAAA's exhibition arm. **There are** four individual gallery spaces."
> → "Gallery 825 **serves as** LAAA's exhibition space. The gallery **features** four separate spaces."

Academic writing showed a >10% drop in `is`/`are` in 2023. Restoring the copula is the fastest de-AI edit available.

### Vague connection
> "In 2017, sources identified John Doe as being **associated with** leadership of ExampleCorp" → "In 2017, John Doe was CEO of ExampleCorp."
> "Professor Jane Doe was **connected with** science education at Example University" → "Jane Doe taught chemistry at Example University."
> "He **is associated with** the Rajhans Orchestra" → "He plays violin in the Rajhans Orchestra."

### Negative parallelism
- Not just X, but Y: "This is **not only dismissive but also unnecessarily harsh**." "**not just a sourcing issue** — **it's a systemic bias**."
- Not X, but Y: "Kusama's self-portrait is **not a mirror but a portal**: **not a representation of self, but a mechanism** for its reinvention." "**Not a career, not a body of work, not sustained relevance** — **just an algorithmic moment**."
- Y rather than X: "**prioritizing empirical consolidation of power** **rather than ideological purity**." (Grok favorite.)

The construction implies the reader held a wrong belief you are now correcting. Usually they didn't.

### Rule of three
"tiles, metals, and plastics" · "drywall, plywood, and other construction materials" · "model making, woodworking, and other craft projects" — three items each, every bullet, regardless of the subject. Especially damning in places nobody stylizes, like commit messages and edit summaries.

## Style-level

### Boldface
> A **leveraged buyout (LBO)** is characterized by the extensive use of **debt financing** to acquire a company. This structure enables **private equity firms** and **financial sponsors** to control businesses… The acquired company's **assets and future cash flows** serve as collateral.

Inherited from READMEs, listicles, slide decks, and sales pitches. Every key term bolded, "key takeaways" style.

### Inline-header vertical lists
```
1. **Historical Context**: The world was rapidly changing after WWII…
2. **Nuclear Arms Race**: The Soviet Union detonated its first bomb in 1949…
3. **Destructive Potential**: The fireball would be 50 km in diameter…
```
Marker, bold header, colon, sentence — repeated down the page. Often with wrong bullet characters (•, -, –, #, emoji) instead of real list markup.

### Em dashes
Used where a human would use a comma, parenthesis, or colon, and usually spaced — contrary to typographic convention, which most humans who reach for em dashes know:
> "one of the admins blocked me — not because of the AI usage itself, which had already been addressed — but because I didn't respond."
> "consensus doesn't grow from silence — it grows from critique, correction, and clarity." (also a rule of three)

Weak on its own; strong in combination. As of a July 2026 study, Claude is the one contemporary model that uses em dashes *more* than professional writers do — so this one applies to you with particular force.

### Other formatting
- Emoji on headings and bullets: "👋 Welcome", "🧑‍💻 About Me", "🎯 What I'm Working On"
- Two-row tables that should be one sentence
- Curly quotes mixed inconsistently with straight ones in the same document
- A level-1 title heading above content that already has a title
- Headings containing only sub-headings, and skipped heading levels
- Thematic breaks between every section

## Meta-text

### Talking to the user inside the artifact
> "Here's a template for your wiki user page. You can copy and paste this and customize it further."
> "If you plan to add this information, ensure that the content is presented in a neutral tone…"
> "Delete this section before submission."
> "In this section, we will discuss the background information related to the topic."

Openers to never use: "Of course!", "Certainly!", "You're absolutely right!", "I hope this helps", "Would you like…", "let me know", "here is a", "a more detailed breakdown".

### Placeholders left in
`[Your Name]` · `[Specific Topic]` · `[Describe the section that needs editing]` · `(Add your channel URL here)` · `(If available)` · access-date `2025-xx-xx`

### Didactic disclaimers
> "**However, it's important to note** that these caucuses operate outside the formal structure and their influence **may vary**."

### Elegant variation
One model output cycled through "the constraints of socialist realism" → "the challenging climate of Soviet artistic constraints" → "state-imposed artistic norms" → "the constraints imposed by the Soviet regime" → "the artistic norms," and separately through "non-conformist artists" → "these artists" → "like-minded artists" → "Russian avant-garde artists." Say the same thing the same way.

## Human signals to preserve

Observed over 25 years of Wikipedia as more common in human text:

- simple is/has phrases: *there is a*, *it has a*
- plain verbs over stiff ones: wrote/authored, moved/relocated, used/utilized, tried/attempted, died/passed away
- definite superlatives: *one of the best*, *is the only*, *was the first*
- hedges and intensifiers: *very*, *perhaps*, *tends to*
- wordy constructions left alone: *as a result of*, *in order to*, *all of the*, *a part of*, *the fact that*

## False positives

Perfect grammar. Formal, academic, or "fancy" prose. Mixed casual/clinical register (common in technical people, in youth, in neurodivergent writing, or in any document with several authors). Bland prose. Transition words alone. Unsourced claims. Correct formatting. Bizarre markup — that points to editor bugs and browser extensions, not models.

Do not chase these. Chasing them degrades good writing and, when applied to other people's work, insults them.
