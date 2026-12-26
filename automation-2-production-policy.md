# Automation 2 Production Policy

This is the operating policy for:

`世界の知らない生きものインフォグラフィック日次制作`

The default is Quality Run. A package is complete only when the Japanese and
English posters work as finished, integrated pieces and the posting copy is
worth reading on its own. Mechanical validation is necessary, but it is not a
substitute for visual or editorial judgment.

This file is the single source of production quality rules. The live Automation
prompt is a short execution entry point, not a second copy of this policy.
Historical logs and package prompts are evidence of earlier runs, not current
instructions. Use templates/visual-and-copy-brief.md for the brief and Copy Lock
syntax; use templates/x-post-copy-template.md for X presentation and copy limits.
Apply the revised card format to new packages; preserve accepted historical art.

## Species-led art direction — revised 2026-10-26

After choosing the species and strongest supported discovery, choose ONE art
direction that makes those features easiest to notice. Crayon/oil-pastel
observation sketches remain an option alongside ukiyo-e/woodblock, cut-paper
or geometric collage, landscape-oriented painting, portrait-oriented studies,
and contemporary art. These are examples, not a fixed menu or assignment.
Consider recent visual variety, but do not require a different style every day,
weekday assignments, quotas, scores or a fixed rotation. Do not choose a species
merely to fill a style slot.

Produce one adopted design per daily package: one Japanese/English pair in the
same medium, palette, composition concept and information hierarchy. Language
reflow is allowed. Do not routinely add multiple style trials or comparisons.
Keep the existing retry budget; a retry is a correction, not another art proposal.

Write a short species-specific Style/medium instruction in both poster prompts:
chosen medium and visible rendering cues; colors, brightness and background
density that support the discovery; diagnostic features that must survive
stylization. Pale paper, handmade texture, a fixed palette and an old poster's
composition are not universal requirements. A landscape treatment must retain
a legible organism; a portrait treatment must preserve nonhuman anatomy; modern
abstraction must not turn diagnostic structures or patterns into another species.
The exact vertical 2:3 canvas, three numbered illustrated explanatory cards,
Evidence/Copy Lock and source gates still apply.

Use a relevant style reference only when useful and label it style-only;
real taxon photographs remain biological identity references. There is no
universal benchmark. The old purple-frog sketch may inform a chosen crayon
treatment's texture, never another medium's acceptance, anatomy or text.
For crayon/pastel specifically, visible strokes must occur in the hero and
card illustrations, not just a paper overlay. For other media, judge the
actual selected medium's visible qualities instead.

Within the existing Japanese-first/full-size/phone-size review, check that
the selected medium is coherent across hero, habitat and cards; species-defining
form, attachment, structures and markings remain reference-grounded; every
diagram still explains the locked claim; and text remains readable against
the chosen palette and background. Apply the same review to English and retries.
Record the selected style and reason in one sentence in sources-qa.md, plus
one concrete observation in its existing visual-QA record. No separate daily
style file, checklist, approval or generation round is needed. A mechanical
pass does not establish visual acceptance. Material failures use the existing
bounded retry rules, then needs review if unresolved.

This user-authorized change replaces the former required crayon medium and
universal benchmark for future production. Preserve accepted historical art,
its prompts and recorded reviews, including the Spotted Garden Eel package.

## Weekly visual reflection inside the daily run

Use the ISO week-year/week in Asia/Tokyo (Monday 00:00 through the following
Monday 00:00, end exclusive), not UTC week or calendar year plus week number.
During the normal finish step of the first successfully completed daily package
in that local week, review the latest up to seven completed packages, including
the current package. View their accepted Japanese posters together at comparable
size; inspect English companions when readability or pairing needs checking.
Use existing images or a temporary comparison view; no new art, obligatory
deliverable, scoring sheet or separate automation.

Briefly assess whether species features come through, explanations are readable,
and the succession of styles is enjoyable. All three may be summarized in one
short paragraph. Repeated styles are valid when they suit the species; do not
invent variety or engagement gains. Use audience reaction only if actual measured
data is accessible, with its source and period; otherwise say reaction data
was unavailable and base the review on visuals alone.

Use daily-quality-loop.md as the completion ledger. After the review, append
one concise paragraph with the exact marker
`[weekly-style-review: YYYY-Www] completed`, actual reviewed package dates/slugs,
findings and at most one next adjustment (or none); mirror the week key in
current state's Weekly visual reflection section. Re-read the current-week
ledger marker immediately before recording. If it already exists, reuse it
and repair only a missing/stale state pointer; never run or append a second
review for the same week. A state pointer without a completed ledger entry
is not evidence of completion. Preserve the pointer during daily state refresh.

First use: the completion pointer is none. The first successfully completed
daily run after activation performs the initial review for its then-current
Tokyo week, using available recent packages even if fewer than seven exist.
No historical weeks are backfilled and this policy edit is not itself a review.
A blocked/incomplete daily package does not consume the week's review. If images
cannot be inspected or the review is interrupted, leave the week incomplete,
keep one short pending note in existing state, and resume it at the next
successful finish in that week. Update an unfinished paragraph rather than
duplicating it. On a later week, review current recent work once; do not catch up
missed weeks. A completed ledger entry written before a crash remains complete
even if the state pointer was not yet updated.

## Operating Targets

- Normal elapsed time: roughly 30-60 minutes after tools respond; do not trade
  away poster coherence or writing quality to meet a timer.
- User touchpoints before publishing: zero by default, one only when evidence
  or a genuinely subjective visual choice cannot be resolved locally.
- Approval budget: batch safe local work; reserve separate approval for
  importing a protected file when required and for GitHub publishing.
- Output: one complete bilingual package, not partial art.

## Responsibility Map

| Area | Source of truth |
|---|---|
| Execution entry point | `automation-2-updated-prompt.md` |
| Production quality rules | `automation-2-production-policy.md` |
| Visual brief / card copy syntax | `templates/visual-and-copy-brief.md` |
| Current run state | `automation-2-current-state.md` |
| Completed/incomplete topics | `infographic-packages/INDEX.md` |
| Package artifacts | `infographic-packages/YYYY-MM-DD-species-slug/` |
| X copy structure | `templates/x-post-copy-template.md` |
| Direct-poster source gate | `scripts/validate_direct_poster.py` |
| Direct-poster normalization after acceptance | `scripts/normalize_poster.py` |
| Optional deterministic fallback | `scripts/compose_poster.py` |
| Package validation | `scripts/validate_package.py` |
| X copy validation | `scripts/validate_x_post_format.py` |
| Run learning | `daily-quality-loop.md` and Automation memory |

## Workload Modes

### Quality Run - default

Use when an official status route is available, sources do not materially
conflict, and the organism has manageable visual-identity risk.

- Use two or three strong sources, not an open-ended literature review.
- Do not request an IUCN screenshot or PDF from the user when an accepted
  official route is directly inspectable.
- Lock the exact bilingual poster copy before image generation.
- Generate a complete Japanese poster and a complete English companion poster
  with Image Gen. Each is a full-canvas artwork, not text laid over a generic
  background.
- Give the three cards species-specific number treatments, spot illustrations,
  and explanatory copy.
- Judge poster coherence and X writing manually in addition to running the
  validators.

### Caution Run - exception

Use only when at least one concrete trigger exists:

- the official IUCN/status route cannot be completed;
- authoritative sources materially conflict;
- taxonomy or Japanese naming is unresolved in a way that affects public copy;
- a population, legal-protection, or ranked-threat claim is central;
- the species has a high lookalike or body-plan risk;
- the user corrects a factual or visual interpretation.

Add only the check needed for the trigger. A Caution Run does not automatically
require a user evidence gate, additional files, or a second reviewer.

### Rescue Run - stop condition

Use when the locked status cannot be supported or a required direct poster
still has materially wrong identity, anatomy, composition, text, or aspect ratio
after one targeted retry for that language.

Preserve the work and mark it `needs review` or `incomplete`. Do not enter an
unbounded generation loop. A text-free base plus deterministic bilingual layout
may be retained as a working fallback, but it does not satisfy completion.

## Quality Workflow

### 0. One-batch preflight

Read, in one batch:

- `automation-2-current-state.md`
- recent Automation memory; targeted full-history searches for duplicates or
  relevant unresolved failures, not an unconditional full-history read
- `infographic-packages/INDEX.md`
- recent package folders
- `git status --short`

From the completed entries, build latest-eight summaries for both broad region
and editorial classification group before topic selection.

Call `load_workspace_dependencies` once. Use the returned bundled Python. If the
loader is unavailable, verify the recorded bundled Python path once by checking
its version, Pillow import, and validator startup.

Do not split ordinary read-only inspection into repeated approval prompts. If
the WindowsApps PowerShell launch fails before execution, make at most one
approved retry in an approval-enabled conversation. In a no-approval automation
context, stop without selecting a topic.

If an existing package is genuinely awaiting evidence or review, resume it
instead of selecting another topic. First check whether the missing official
evidence can now be inspected directly; do not repeat an obsolete user request.

### 1. Topic and evidence viability

Reject completed topics using accepted scientific names, synonyms, English and
Japanese aliases, and slugs across full-history memory, INDEX and package files.
Distinguish a mere candidate mention from an actual completed/retired package.
Review both the
most recent eight completed broad regions and the most recent eight editorial
classification groups.

Use these editorial classification groups:

- Mammals
- Birds
- Reptiles
- Amphibians
- Fishes
- Insects
- Other invertebrates
- Plants
- Fungi and lichens

These are practical selection buckets rather than formal taxonomic ranks.
Record the organism's exact lineage separately in Evidence Lock.

#### Topic diversity — revised 2026-10-10

The editorial goal is a varied journey through living things, across and within
classification groups. Unfamiliar species remain welcome, and familiar species
may appear occasionally through a supported, less familiar trait or behavior.
Fame is not a rejection gate. Never describe a familiar species as obscure or
erase local and Indigenous knowledge by claiming it was unknown to everyone.

Before selecting, summarize the latest eight completed regions and groups and
scan the latest twenty entries for repeated subgroups, body forms, habitats and
discovery hooks. Use existing INDEX and package notes without historical
backfill or a new tracking file. The eight-entry window alone can miss recurring
bats or frogs just beyond its edge.

Screen a small slate of three or four credible candidates from meaningfully
different lineages and ways of life. Consider variation within groups: Mammals
must not default to bats, nor Amphibians to frogs. Include familiar-species
possibilities in the search without reserving a fixed slot. Compare silhouettes,
habitats, behaviors and stories as well as regions and classification labels.

For a previously deferred candidate, read its last recorded blocker before
reusing it. A focused check must advance that blocker or test a concrete new
lead; repeating the same unresolved status/name/reference note does not make
a meaningful comparison. If readiness has not advanced, retain the reason in
the existing notes and replace that slate entry with a credible alternative
within the same three-or-four-candidate budget. This is not a cooldown or a
permanent exclusion, and does not require full Evidence Lock for every candidate.

Keep full-history duplicate exclusion, supported naming, reliable evidence and
usable visual identity as hard gates. Among viable candidates, weigh discovery
strength and contribution to variety together. Diversity actively informs
selection; it is not merely a tie-breaker. When recent entries cluster, favor a
contrasting subgroup, body form, setting or story. Consecutive broad-group
entries are acceptable when their forms and ways of life differ substantially.
Do not impose equal quotas, fixed cooldowns or a rigid rotation.

If evidence or reference failures leave only another similar subject, make one
bounded replacement search in a contrasting lineage before selecting. Do not
let source convenience repeatedly narrow the series. If the similar candidate
still offers the best supported discovery, record the tradeoff briefly.
Once selected, preserve the topic through normal tool friction.

In sources-qa.md, record the candidate slate with these short fields:
- Familiarity and discovery: the supported natural-history observation that
  earns attention; for a familiar species, identify its less familiar aspect.
- Contribution to variety: subgroup, body form, habitat or story differences
  from recent entries, including any material repetition.
- Conservation context: the directly supportable official status or scoped
  habitat/population information, without manufacturing urgency.
- Local-knowledge caution: wording avoids claims of universal ignorance.

Record one concise selection rationale. No numerical scoring or extra review
round is required. This design supersedes historical unfamiliarity gates and
rotation-only tie-breaker instructions.

Keep official conservation evidence as context rather than selecting for
severity. LC and familiar species are eligible when their discovery and
contribution to variety are strong. Report the actual verified category;
never imply that every subject is threatened.

If an assessed candidate's official record or assessment date cannot be
directly confirmed, screen another assessed candidate before considering an
unassessed species. A completed no-global-assessment route remains an
intentional exception for a strong discovery topic, not a shortcut around
evidence. Do not complete two consecutive no-global-assessment packages unless
credible assessed alternatives fail naming, evidence or visual gates. Record
the exception and reason in sources-qa.md and Automation memory.

Incomplete, needs-review and retired packages do not fill a completed rotation
slot, but retain their duplicate and visual-risk exclusions unless the user
explicitly requests a revisit.

Before locking:

- confirm the accepted scientific name, then collect historical synonyms,
  incorrect subsequent spellings, and English common-name aliases from the
  taxonomy and biological sources; search the IUCN route under each before
  concluding that an official assessment is absent;
- identify the supported English and Japanese public names;
- record familiarity/discovery, contribution to variety, conservation context,
  and local-knowledge caution under Topic diversity above;
- assign exactly one editorial classification group from the nine-group list;
- identify an official IUCN page, assessment PDF/DOI, or completed official
  no-assessment search route;
- identify one authoritative taxonomy/name source;
- identify one authoritative biological source for the three public claims and
  the organism's visual identity;
- choose one curiosity doorway that can carry both poster and post.

Before locking a visually high-risk topic, confirm that its diagnostic anatomy
can be carried by either a usable authoritative visual reference or a
well-represented body plan. If identity depends on rare combinations such as a
skin-covered face plus nonstandard digit hierarchy and specialized claws, and
no usable reference image can be supplied to Image Gen, reject the topic before
Copy Lock rather than relying on prose alone or entering an open-ended retry
loop.

Use the compact visual identity section from templates/visual-and-copy-brief.md
inside sources-qa.md. Lock 3-5 defining features against identified real
reference regions/descriptions before specifying a pose. Where sex, age or
natural variation matters, compare a small set of exact-taxon views. Do not
replace visible reference geometry with speculative prose. State what the pose
may naturally hide. Reuse the first usable local reference set; do not repeatedly
export it or perform a large gallery export when one focused set suffices.
Limit the initial exact-taxon bundle to three role-distinct images; add a fourth
only when documented sex, age, or stage variation materially changes the visual lock.
Before bundling, use the exposed asset name and visible thumbnail to exclude range
maps, threat photographs, logos and other non-identity assets from that cap.

Bound reference acquisition by elapsed waiting as well as image count. Prefer
an observed direct-media route or an already usable saved reference when it
provides the same evidence. Set a tool timeout when supported. After five
minutes without a usable file, stop/cancel that route where supported and try
at most one already identified alternative; limit controllable waiting across
both routes to ten minutes. Preserve the selected species. If the available
references still cannot settle material identity, retain the work as needs
review under the existing evidence gate rather than generating from guesswork.
A yielded call is not cancelled: if the tool cannot interrupt its underlying
operation, record the actual overrun, avoid duplicate requests and do independent
work when possible. Do not claim a hard timeout was enforced. In the existing
QA/quality-loop note record route, elapsed wait and fallback/overrun; eventual
download success does not resolve recurrent latency. Verify the timing change
on the next real transfer, without a separate benchmark or tracking file.

Only a visually high-risk species may use one optional text-free identity
anchor before the Japanese poster. Validate the anchor against real references;
it is not itself evidence. This adds at most one generation, not a separate
retry loop. An unacceptable anchor pauses visual production until the evidence
or pose is resolved. Normal low-risk topics go directly to the poster.

When a behavior exposes normally hidden anatomy, the visual reference check
must settle five separate properties before prompting: the exact external
aperture position, its opening direction, the internal-to-external origin of
the structures, the exact bilateral count, and a camera angle that can show all
four without turning the whole head or body into the opening. Record these in
Evidence Lock. If available photographs and diagrams cannot settle them, do
not ask a full poster generation to infer the mechanism from prose alone.

Do not create a provisional package merely to ask the user for files. Request
user-supplied evidence only when the official route remains blocked, ambiguous,
or conflicting after the direct check.

### 2. Evidence Lock and Copy Lock

Create the package and settle:

- English, Japanese, and scientific names;
- editorial classification group and exact lineage;
- broad native region and habitat;
- exact status footer and assessment year/check year;
- exactly three complementary source-supported discoveries, strongest first;
  habitat, visible identity and behavior are options, not mandatory card slots;
- visual identity guidance and important negative constraints;
- one emotional doorway: unusual structure, hidden habitat, seasonal life,
  surprising behavior, or another source-supported discovery hook.

Use the official IUCN global category by default when one exists. Keep national
or regional legal status in source/context unless the user asks otherwise.

Treat an IUCN citation, release, amendment, or `Year Published` year as
publication context until the official field-level `Date Assessed` is directly
confirmed. Never substitute the citation/release year for the assessment year
in a public footer. If the category is confirmed but the field-level assessment
year remains unavailable, keep Evidence Lock unresolved and the package
`needs review` rather than generating a dated status footer.

Do not invent IUCN `NE`. When a completed official search finds no global
assessment, use:

- `IUCN世界評価は確認できず（YYYY年確認）`
- `No global IUCN assessment confirmed (checked YYYY)`

Substitute the actual search year in Asia/Tokyo. In sources-qa.md, use a single
`IUCN check:` line with Global, category, Date Assessed (DD Month YYYY or
YYYY-MM-DD) and record ID or official species URL. When a completed official
search finds no global assessment, use the English checked-year phrase on
that line with the search details. Blocked access alone never qualifies.

Write:

- `README.md`
- `sources-qa.md`
- `infographic-copy-ja.md`
- `infographic-copy-en.md`
- `image-prompt-ja.md`
- `image-prompt-en.md`
- `x-post-ja.md`
- `x-post-en.md`

README must contain:

`Workflow mode: Quality Run`

`Editorial classification group: <one allowed group>`

New infographic-copy files use `Copy format: cards-v2` as specified in
templates/visual-and-copy-brief.md: exact title, scientific name, three heading
and explanation pairs, and a short label-free status footer. Lock all nine
text strings before generation. Each explanation adds a supported observation,
mechanism, condition, contrast or change beyond its heading; a longer paraphrase
of the heading is insufficient. Plan the main post and story reply alongside
the cards, using the distinct information roles in the X template. Verify and
record any additional story fact before art; do not invent extra biology merely
to avoid repetition.
Existing three-label packages remain supported and are not rewritten.

Each image prompt:

- requests a complete vertical 2:3 poster, not a mockup;
- includes the chosen species-specific Style/medium instruction above;
- includes a `Text, verbatim:` block matching Copy Lock exactly;
- gives one identifiable hero organism an accurate body plan, posture, and
  habitat;
- requests exactly three numbered observation cards;
- gives each card a species-specific illustration, its locked heading and
  explanatory sentence with sufficient space in both languages;
- reserves a quiet integrated footer;
- bans extra text, logos, watermarks, fake maps, invented anatomy, duplicated
  hero organisms, and generic lookalike substitutions.

For fungi, lichens, sessile invertebrates, and other organisms whose identity is
defined by growth form rather than a familiar animal body plan, the first prompt
and visual gate must lock attachment substrate, relative scale, low-versus-raised
profile, surface texture, branching or lobe geometry, and the nearest false
silhouettes. Reject a mechanically valid poster when a diagnostic crust, stroma,
colony, or attached body is redrawn as a hand, flower, coral, starfish, root,
tentacle mass, or other materially different growth form.

The layout must be composed around the actual silhouette and habitat. Do not
default to three equal software-style rectangles. Card size, placement, border,
icon, and color may vary to support the species, while remaining a coherent
paired-language design.

Build both X files from `templates/x-post-copy-template.md`. New packages
contain four fenced `text` blocks: main post, story reply, ALT text, and labeled
source/context reply.

Follow templates/x-post-copy-template.md for attachments, hooks, story progression,
identity lines, hashtags and the Japanese series ending. Do not duplicate those
rules here. Both language packages remain complete; the X main post attaches
its own language's single poster by default. No account interaction or automatic
posting is part of producing a local-ready package.

Run once:

```text
<bundled-python> scripts/validate_package.py --pre-image <package>
```

Do not start visual production until it passes.

### 3. Complete bilingual poster production

Generate the Japanese poster first as a complete Image Gen artwork:

```text
images/species_slug_japanese_imagegen_YYYY-MM-DD.png
```

Before visual review, editing, companion generation, or normalization, run the
direct-source gate immediately:

```text
<bundled-python> scripts/validate_direct_poster.py \
  --input <direct-imagegen.png>
```

Run this after every initial generation and retry. It must pass exact vertical
2:3 dimensions and reject any material near-white or transparent edge band.
A ratio or blank-canvas failure is a rejected generation, even when the outer
PNG dimensions happen to be `1024x1536`. Do not crop, stretch, pad, locally
extend, or reflow it into compliance. Do not use the failed pixels as an edit
target or image reference; carry forward accepted art direction in words and
make a fresh generation on a new 2:3 canvas. That fresh generation consumes the
one allowed retry for the language.

After the source gate passes, inspect the Japanese poster before generating the
companion. Accept it only when:

- the selected art direction passes the medium-appropriate visual review above;
- the organism is immediately identifiable and no diagnostic structure is
  invented, detached, or duplicated; natural perspective occlusion is allowed
  when the chosen viewpoint clearly explains it and species identity does not
  depend on forcing the hidden structure into view;
- when limb anatomy is material, trace every visible limb from its shoulder or
  hip origin through a coherent path to its endpoint. Do not require a far-side
  limb, origin, or endpoint to be visible when the body naturally occludes it;
  reject only implausible disappearance, merging, duplication, or detachment;
- for a broad-bodied quadruped viewed dorsally or in dorsal three-quarter,
  require both hind-foot endpoints outside the torso only when the pose and
  camera angle should expose both. Do not reject a coherent lateral or
  three-quarter pose solely because a far-side limb is naturally hidden;
- title, name, three cards, and footer form one visual system;
- all three cards contain a visible number, species-specific spot art, and
  useful explanatory copy;
- when hidden feeding anatomy is shown, verify the aperture position, opening
  direction, inside-to-outside origin, bilateral count, and intact surrounding
  body independently; a correct count does not excuse an opening placed across
  the face, neck, or body;
- inspect each card's explanatory line as typography, not only as extracted
  characters: it must sit comfortably inside its own card with readable
  margins and remain visually paired with that card's spot art;
- the hero remains dominant and unobstructed;
- text is legible enough for mobile viewing;
- the result feels authored for this species rather than filled into a generic
  template.

Before rejecting anatomy or pose, record one concise reason in sources-qa.md:
observed feature -> specific reference/source or demonstrable structural
contradiction -> minimum correction. Separate a confirmed error from unresolved
identity evidence and a visual preference. A single reference angle, hidden
feature or impression that a pose looks unfamiliar is not proof of error.
For material uncertainty, make one focused reference check within the existing
acquisition budget; if it remains unresolved, preserve the source as needs
review instead of using a speculative retry. User-requested visual preferences
are recorded as preferences, not retroactive biological-error claims. This
reason is part of the existing review, not an extra approval or reviewer step.

Choose the retry type before the one allowed Japanese retry:

- use a targeted edit only when the source gate passes and the defect is truly
  localized while the hero topology, full canvas, and overall composition are
  already acceptable;
- use a fresh generation for wrong ratio, blank bands, global reflow, a
  pose-induced anatomy error, or any change that must rebuild the silhouette;
- label every supplied image explicitly as `edit target` or `reference image`;
  never let a rejected source silently become the base canvas.

For difficult movement or mechanisms, keep the main hero in a stable natural
pose. Choose an attached/contextual detail inset, diagram, comparison, or complete
miniature only if it best explains that card. A miniature full animal is not
mandatory; never draw an apparently detached or floating body part. Correct
limb count does not compensate for a wrong species silhouette or pattern.
After every retry compare ALL defining features with real references, including
features outside the requested change. Do not discard good art merely because
a far limb is naturally occluded. If the same material anatomy defect remains
after the retry, preserve the artifacts and enter Rescue Run.

Then generate the complete English companion:

```text
images/species_slug_english_imagegen_YYYY-MM-DD.png
```

Use the accepted Japanese poster as a visual reference when the tool supports
it, or carry forward its art direction explicitly. Preserve the species,
habitat, palette, selected medium, hierarchy, and card concept without forcing
pixel-identical placement. Inspect it against the same standard and make at
most one retry for a material English-version issue. Run the direct-source gate
immediately after the initial English generation and after its retry; the same
edit-target eligibility rules apply.

When the English Copy Lock contains ASCII punctuation, state its exact spacing
in the first English Image Gen prompt, for example `no space before the colon`,
`one space after the colon`, and `one space before (EN)`. This is part of the
initial prompt, not a reason for an extra regeneration.

Only direct posters that passed the source gate and the visual acceptance check
may be normalized.

Normalize each accepted direct source to the canonical posting size:

```text
<bundled-python> scripts/normalize_poster.py \
  --input <direct-imagegen.png> \
  --output <posting.png>
```

The result must be exactly `1024x1536`. Local text-safe repair is allowed only
for a localized generated-text defect on a source-gate-passing poster when it
preserves the integrated artwork. It must not repair dimensions, canvas bands,
anatomy, pose, or global layout, and it must not flatten the poster into the
deterministic Fast Run layout. If text cannot be repaired without redesigning
the poster, use the one Image Gen retry or mark the package `needs review`.

`scripts/compose_poster.py` remains available for old Fast Run packages,
diagnostic mockups, or preserved rescue artifacts. Its output alone cannot
complete a new Quality Run.

### 4. Editorial, visual, and mechanical QA

Generate eight posting sidecars from the two primary X files with:

```text
<bundled-python> scripts/sync_posting_sidecars.py <package> --write
```

Without --write the command only checks for drift. It refuses ambiguous selected
posting images and validates both input sets before writing. Edit the X files,
then regenerate sidecars; never maintain their text independently.
README links prominently to `x-post-ja.md`, `x-post-en.md`, both direct Image
Gen posters, both posting PNGs, and the sidecars.

Perform one deliberate QA pass:

- rerun the direct-source gate for both canonical direct posters before any
  subjective review, and confirm both posting PNGs are exactly `1024x1536`;
- compare silhouette, diagnostic structures, posture, and habitat with the
  authoritative visual reference;
- reject invented, detached, duplicated, merged, or implausibly missing
  structures; allow anatomically natural perspective occlusion;
- confirm one hero organism and exactly three numbered illustrated cards;
- confirm title, scientific name, all card headings/explanations and footer
  match Copy Lock; label-format historical packages keep their three labels;
- judge the integrated composition at full size and phone size;
- reject generic dashboard/card styling or cards that bury the hero;
- confirm the main post is the short image-attached doorway and the first reply
  carries the connected natural-history story;
- read each story reply aloud and compare meaning across main post, cards and
  reply: each adds useful information, and the reply continues with a verified
  detail beyond the cards. Rewording the same facts is not enough. ALT remains
  a faithful accessible account of the poster and is exempt from this novelty
  check;
- compare the latest two completed X files and rewrite any repeated opening or
  sentence pattern;
- confirm ALT text describes the actual accepted poster;
- confirm sidecars match the fenced blocks.

Run:

```text
<bundled-python> scripts/validate_package.py <package>
```

Apply deterministic fixes directly and rerun only the failed check. Machine
success is not enough when the poster or prose is visibly weak. Ask the user
only when the remaining issue requires factual interpretation or subjective
visual taste.

The package command includes X-format validation and direct-source checks.
Use their standalone commands only for immediate generation gates or diagnosis.
X counting uses the pinned official twitter-text dependency offline with Node.js;
see scripts/README.md for one-time setup. Never fall back to Python len().
Record selected image paths, actual selected-attempt prompt paths, references
and acceptance caveats as described in the brief. User adoption and mechanical
pass must not be reported as certification of an unchecked biological feature.

### 5. Finish once

After final QA, perform the weekly visual reflection here only when due under
the rule above. Record it within the existing log/state update, not a separate
run or extra daily report. Then update in one batch:

- package README;
- `infographic-packages/INDEX.md`;
- `automation-2-current-state.md`;
- Automation memory and one short Daily Quality Loop entry.

Record the broad region and editorial classification group in the package
README and INDEX entry. Replace the short current-state snapshot in place.
Maintain a single active package or NONE, next action, latest completion,
publication state, weekly pointer and unresolved issues. Derive the latest
eight from INDEX at preflight. Keep resolved issues and closeouts in the log.
After each completed INDEX entry, run `<bundled-python> -B scripts/build_gallery.py --require-package <package>`.
Confirm success and the verified bilingual entry before reporting the gallery updated.
Keep the previous page on failure and record a pending retry in current state.
Run `scripts/build_gallery.py --if-stale` at preflight to recover interrupted updates.
Daily gallery updates stay local until the user requests GitHub publication.
For a gallery release, include the HTML, Markdown catalog, assets and both
poster languages. Verify every link against the Git tree before pushing.

Mark the package `completed, local-ready`. GitHub publishing is a separate
approval-enabled closeout.

## Required Quality Run Package

```text
README.md
sources-qa.md
infographic-copy-ja.md
infographic-copy-en.md
image-prompt-ja.md
image-prompt-en.md
x-post-ja.md
x-post-en.md
thread-drafts.md                 # only when needed for free-tier X limits
images/
  species_slug_japanese_imagegen_YYYY-MM-DD.png
  species_slug_english_imagegen_YYYY-MM-DD.png
  species_slug_japanese_posting_YYYY-MM-DD.png
  species_slug_english_posting_YYYY-MM-DD.png
  eight posting sidecars
```

The two complete direct Image Gen posters and their exact-size posting versions
are canonical assets.

## Public-Copy Rules

- Discovery and education first; no blame, rescue, or unsupported urgency.
- Exactly three observation notes.
- Each note connects a visible trait, habitat, or behavior to meaning, with the
  most surprising supported observation first.
- Every note card has a visible number, a small species-specific illustration
  or icon, and explanatory copy rather than a bare label.
- No population number unless current, scoped, and necessary.
- Keep naming caveats in `sources-qa.md`, not on the poster.
- Use a short label-free status footer.
- Keep source labels only in source/context replies.
- Treat the main post as a short image-attached doorway: hook, identity,
  conservation footer, and hashtags.
- Treat the first story reply as a miniature natural-history story, not as
  three poster labels joined by line breaks.
- Count the four posting blocks independently and trim only the block that
  actually exceeds its limit.

## Approval and User-Input Rules

Do not ask the user to approve routine local reads, copy drafting, image
generation, validation, or state updates when the environment permits them.

User input is appropriate only when:

- an official evidence route remains unavailable or conflicting;
- a visual choice cannot be resolved objectively after the allowed targeted
  retry;
- the user must supply a protected/local file;
- an external publish or other consequential action needs approval.

Batch related safe shell work whenever practical.

## GitHub Closeout

No-approval automation runs stop at `local-ready`.

In an approval-enabled closeout:

1. Preview `scripts/check_publication.py <package>` with bundled Python.
   Review the content of INCLUDE files, stage only approved paths and INDEX.
   Keep reference photos, screenshots and evidence local. For explicitly
   approved exceptions, review the exact path in APPROVED_EXTRAS first.
2. Run `scripts/check_publication.py --staged <package>`, inspect
   `git diff --cached --name-status` and stop on any out-of-scope changes.
   Repeat for the metadata commit. Commit and push to `origin/master`;
3. verify `refs/heads/master`;
4. update README/INDEX from `local-ready` to `published`;
5. make the small metadata commit, push, and verify again.

## Daily Quality Loop

Record at most one concrete issue per run. Do not add a gate or checklist item
for every one-off problem. Change policy, template, prompt, or validator only
when the same material cause repeats or one serious public-quality failure
shows that the production architecture is wrong.
