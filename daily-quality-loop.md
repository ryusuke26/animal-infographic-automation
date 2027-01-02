# Daily Quality Loop

## Active guidance — revised 2026-10-26

Read this active guidance and current state's unresolved carryover during
preflight. The production policy and two production templates are authoritative.
Earlier dated entries below are history, including superseded diagnoses; do
not reinstate full-limb visibility or bare-label rules from those entries.

- Prioritize reference-grounded species identity and natural posture. Review
  every defining feature after a correction, including features not edited.
  Use the policy's contradiction record before rejecting anatomy or pose;
  keep unverified features and visual preferences distinct from confirmed errors.
- Follow the production policy's Topic diversity design: consider within-group,
  visual, habitat and story variety; familiar species may offer unfamiliar
  discoveries. Old unfamiliarity gates and rotation-only tie-breaker notes are
  superseded. No fixed quotas or cooldowns apply.
  Reused deferred candidates must advance their recorded blocker; do not fill
  the slate with the same unresolved entries.
- Use cards-v2 for new packages; lock a heading and explanatory sentence per card.
  Plan cards, main post and story together under the X template's information
  roles; paraphrases alone do not add value. ALT remains complete and accessible.
- After selecting the species and strongest discovery, choose one suitable art
  direction under the policy; keep the daily Japanese/English pair consistent.
  Crayon/pastel, woodblock, collage and other treatments are available without
  compulsory daily changes, weekday assignments or quotas. Judge the chosen
  medium, diagnostic features and readability; no universal sketch benchmark
  or pale-paper/layout rule. Record one short selection reason in sources-qa.md.
- At the first successful daily finish in each Asia/Tokyo ISO week, follow the
  policy's Weekly visual reflection: compare recent accepted work, record one
  concise completed week marker here and mirror it in current state. Check the
  ledger before recording to avoid duplicate reviews; first use is the first
  successful run after activation, with no historical backfill. Do not invent
  audience metrics. No separate weekly automation or mandatory extra deliverable.
- Apply the policy's elapsed-time/fallback budget for reference access and reuse
  the first usable local bundle. Record uninterruptible overruns honestly;
  eventual transfer success does not by itself resolve repeated latency.
- Edit X posting sets once and generate sidecars; use X-weighted text counts.
- Use one language-matched image per X main post by default. Distribution
  experiments are optional and must not add daily production gates.
- Keep only unresolved follow-up in current state. Preserve completed packages
  and their recorded acceptance caveats unless a scoped user correction applies.

The remaining procedural sections describe the learning method; read them when
updating a counter or resolving a recurrence. Search dated history only for a
specific relevant failure or alias. Do not reread the entire log every run.

Use this memo to improve the recurring infographic workflow without turning
each run into a growing checklist. The goal is small, repeated learning:
record the most important drift, carry one useful change into the next run,
and only update skills or policy when a failure pattern repeats.

## Daily Entry

At the end of each package run, write one to three entries in automation
memory. Prefer one entry. If nothing meaningful drifted, write one short
`issue: none` entry so future runs know the loop was checked.

```text
Daily Quality Loop
- issue:
  priority:
  tags:
  cause:
  next_action:
  tomorrow_change:
```

Keep entries concrete. Do not write broad lessons, wish lists, or speculative
future systems. The `tomorrow_change` should be one thing the next run can
actually do.

## Priority Order

When several problems happen in one run, record them in this order:

1. `fact-risk` - possible factual error, status error, source misuse, or
   jurisdiction mix-up.
2. `publish-blocker` - a problem that stopped or nearly stopped completion.
3. `quality-drift` - repeated or noticeable decline in Japanese copy, visual
   identity, layout, tone, or audience fit.
4. `ops-friction` - process friction, wasted time, tool failure, or confusing
   handoff that did not threaten publication.

If only one issue can be recorded, choose the highest priority issue.

## Initial Tags

Use these tags first. Add a new tag only when an issue does not fit and the
same kind of issue is likely to matter again.

```text
#IUCN-unavailable
#source-conflict
#old-status-risk
#literal-ja
#tone-drift
#noun-stack
#post-story-compression
#species-identity-drift
#image-text-error
#layout-overcrowded
#source-canvas-drift
#topic-classification-drift
#workflow-friction
```

## Next Actions

- `ignore` - one-off issue, already fixed, unlikely to repeat.
- `watch` - no change today, but use the tag so a future repeat is visible.
- `skill-candidate` - do not edit a skill yet, but count this toward a future
  skill or policy change.
- `fix-now` - fix the current package or policy before completing the run.

`watch` is only a light flag. It does not create a task by itself.

## Escalation Rules

- `fact-risk`: one occurrence triggers `fix-now` when public facts, status,
  jurisdiction, or evidence selection may be wrong.
- `publish-blocker`: two unresolved occurrences with the same tag trigger a
  policy, prompt, template, validator, or execution-path improvement.
- `quality-drift`: three unresolved occurrences with the same tag trigger a
  skill, prompt, template, or validator improvement.
- `ops-friction`: three unresolved occurrences with the same tag, or one large
  time sink, trigger a small workflow or execution-path improvement.

Do not update a skill or policy for every single logged issue. Single issues
usually stay in memory. Repeated tags become candidates.

## Automatic Counting And Improvement

This loop is active work, not a passive diary.

At Phase 0 of every run:

1. Read unresolved carryover and recent Daily Quality Loop entries; search
   Automation memory for the affected tag only when a recurrence needs counting.
2. Count that tag from its most recent `counter_reset` or `improvement_applied`
   record. Older resolved occurrences do not count; do not rescan every tag.
3. Record any tag that is one occurrence below or already at its threshold.
4. Carry the highest-priority unresolved threshold into the current run.

At Phase 5, after recording the current issue:

1. Recount the affected tag.
2. If the threshold is reached, automatically apply the smallest safe,
   deterministic improvement that addresses the repeated cause. Prefer, in
   order: prompt/policy clarification, template change, validator check, then
   a skill change.
3. Do not auto-apply subjective taste changes, new factual claims, external
   side effects, or broad redesigns. Record these as `needs decision` instead.
4. Validate the changed files and synchronize the live Automation prompt when
   execution instructions changed.
5. Write this resolution block to automation memory:

```text
Improvement Resolution
- tag:
- count_since_last_fix:
- threshold:
- improvement_applied:
- files_changed:
- validation:
- counter_reset: yes

```

After `counter_reset: yes`, later occurrences begin again at 1. Counts are by
the same tag and materially similar cause; do not combine unrelated failures
just because they share a broad operational label. When a tag is too broad,
split it into a more precise reusable tag before counting.

## Source Access And IUCN

Do not convert "IUCN could not be opened" into a confident status claim, and
do not convert failed access into a completed "no assessment confirmed"
footer.
When the live IUCN page is unavailable:

1. Retry during Evidence Lock when it is cheap.
2. Check official PDFs, official status-change tables, or a previously saved
   official screenshot/snapshot.
3. If an official snapshot is used, state the snapshot date or access caveat.
4. If an official route or completed official search supports no global
   assessment, use short label-free evidence-availability wording such as
   `IUCN世界評価は確認できず（2026年確認）` or
   `No global IUCN assessment confirmed (checked 2026)`.
5. If only secondary sources are available, remove the IUCN category from
   public copy and mark the status route unresolved; do not mark the package
   `completed` from that evidence alone.
6. If the IUCN category is central to the story and no official basis can be
   confirmed, mark the package `needs review`.

## Sub-Agent Use

Do not spawn sub-agents as a routine way to make the workflow feel safer. Use
them only when they are likely to catch a high-impact issue:

- IUCN or another authoritative source is unavailable.
- Authoritative sources conflict.
- A status, population, legal protection, or threat claim is prominent.
- The species has high lookalike or anatomy risk.
- The same quality tag appeared in a recent run.
- The current package is close to `needs review` or publication blocking.

Routine copy polish, normal final QA, and low-risk layout checks should stay
local unless one of the triggers above is present.

## Periodic Review

After five to ten completed packages, skim the recent Daily Quality Loop
entries and the final Japanese publish rewrites for about 15 minutes. Pick at
most one skill, prompt, template, or policy improvement from that review.

Do not add date-window counting, dashboards, or extra tracking unless the
simple tag loop stops working in practice.

## 2026-10-10T21:07:57+09:00 — Lesser Flamingo GitHub closeout

- At the user's request, published the accepted package, INDEX and authorized policy/template improvements in content commit 670c5282e0674eb1735c792765e1216ea5e0a4de. Verified exact remote origin/master SHA before marking completed, published; publication records synchronized in the metadata closeout.
- Full package validation, staged whitespace and existing asset hashes passed. Artwork, Copy Lock and posting copy preserved during closeout. Unrelated cleanup script excluded. User reports the topic was already posted to X; the revised local copy is an editorial example, not asserted to match the live post. No assistant X action.
- Existing reference-latency verification is the sole operational carryover for the next actual production run. No new quality rule from closeout.

## 2026-10-10T20:12:16+09:00 — User-authorized workflow and posting follow-up

- User confirmed the card/post repetition concern and authorized the review's actionable improvements. Updated policy/templates for distinct information contributions, grounded anatomy-rejection reasons, reference waiting/fallback and deferred-candidate progress. Existing Automation entry point already reads these authoritative files; its prompt and schedule need no change.
- Applied the copy approach to current Lesser Flamingo JA/EN posting sets: swimming extends the feeding hook; chick groups and juvenile plumage continue beyond the cards. Direct FSG/BirdLife checks recorded in sources-qa.md. Six sidecars updated; full package QA passed. Artwork, Copy Lock and ALT preserved; no historical-package rewrite or Git/publication action.
- Concrete learning: wording variation alone does not add information. Review the card/post/story meaning together and trace any added biology to its source; ALT remains an accessible account of the image.
- Remaining verification: reference-access limits are now explicit, but reduced latency must be measured on the next real transfer. A tool that cannot cancel must be logged as an overrun, not reported as respecting a hard deadline. This is current state's only operational carryover; no invented recurrence count/reset.

## 2026-10-09T22:48:30+09:00 — Whale Shark GitHub closeout completed

- Published accepted bilingual package and INDEX in content commit 41cb6648858cd75bd752b5c0638ac9693211f4f9; exact remote origin/master verified before changing publication state.
- Scoped publication metadata synchronized; package QA/asset hashes/pixel identity and staged whitespace checks pass. Only trailing blank lines required deterministic cleanup; no new quality rule. No X post, no unresolved carryover.

## 2026-10-09T19:05:20+09:00 — Whale Shark Quality Run completed

- issue: IUCN reference export took about 63 minutes before successfully returning one photograph.
- priority: ops-friction contained
- tags: #reference-export-latency #first-pass-visual #local-ready
- cause: slow pageAssets bundling; biological/evidence fields themselves were readable.
- next_action: retained the downloaded exact-taxon photo, reused the compact two-photo bundle and completed both posters and QA without changing topic.
- tomorrow_change: no policy change; continue bounded reference reuse.


## 2026-07-28 — Kea English footer spacing

Daily Quality Loop
- issue: the first English poster changed the locked footer from
  `2017: Endangered (EN)` to `2017 : Endangered(EN)`.
  priority: quality-drift
  tags: #image-text-error
  cause: the prompt required verbatim text but did not spell out the exact
  ASCII spacing around the colon and parentheses.
  next_action: resolved by one targeted English correction
  tomorrow_change: state ASCII punctuation spacing explicitly in the first
  English Image Gen prompt

Improvement Resolution
- tag: #image-text-error
- count_since_last_fix: 3
- threshold: 3
- improvement_applied: explicit first-prompt spacing invariants for English
  ASCII punctuation
- files_changed: automation-2-production-policy.md,
  automation-2-updated-prompt.md, automation-2-current-state.md
- validation: Kea visual/text QA, X validation, full package QA, prompt sync,
  and whitespace checks passed
- counter_reset: yes

## 2026-07-28 — Four-part posting sequence and English-name hashtag

Daily Quality Loop
- issue: the posting set flattened the short image-attached main post and the
  fuller first-reply story into one block, so an overflow correction compressed
  the wrong surface.
  priority: quality-drift
  tags: #post-scope-drift
  cause: the workflow modeled main post, ALT, and source reply but did not
  represent the story reply as its own posting target.
  next_action: resolved by restoring the fuller Kea body and recording
  a four-block posting set: main post, story reply, ALT, and source reply
  tomorrow_change: attach both language posters to the short main post, put the
  fuller story in the first reply, trim only the block that actually overflows,
  and add the English common-name hashtag to both main posts

Improvement Resolution
- tag: #post-scope-drift
- count_since_last_fix: user-directed standardization
- threshold: explicit user preference; no automatic threshold wait
- improvement_applied: canonical four-block posting sequence, eight synchronized
  sidecars, minimal story-reply overflow trimming, and mandatory English-name
  hashtag such as `#Kea`
- files_changed: templates/x-post-copy-template.md,
  automation-2-production-policy.md, automation-2-updated-prompt.md,
  scripts/validate_x_post_format.py, automation-2-current-state.md, and Kea
  posting files
- validation: current bilingual four-block X format, misplaced-story rejection,
  hashtag rejection, eight-sidecar package QA, live-prompt equality, and
  whitespace checks passed
- counter_reset: yes

## 2026-08-01 — Direct-source canvas gate

Daily Quality Loop
- issue: the Russian Desman Japanese canonical direct/posting pair had exact
  `1024x1536` outer dimensions but retained a 91px blank right-edge band; an
  earlier wrong-ratio generation had been allowed into the correction path.
  priority: publish-blocker
  tags: #source-canvas-drift
  cause: aspect and canvas integrity were checked after visual correction and
  acceptance, while the mechanical validator checked dimensions but not blank
  rendered canvas.
  next_action: reopen the package as `incomplete, needs review`; regenerate the
  Japanese poster on a fresh 2:3 canvas and do not use either rejected image as
  an edit target
  tomorrow_change: run the direct-source gate immediately after every
  generation or retry and before viewing, editing, referencing, companion
  generation, or normalization

Improvement Resolution
- tag: #source-canvas-drift
- count_since_last_fix: 2 materially related source-canvas failures, including
  the rejected Ringtail wrong-ratio companion and the Russian Desman blank-band
  correction
- threshold: 2 publish-blockers
- improvement_applied: exact 2:3 and blank-edge source gate, edit-target
  eligibility rules, fresh-canvas retry routing, and final package enforcement
- files_changed: `scripts/validate_direct_poster.py`,
  `scripts/normalize_poster.py`, `scripts/validate_package.py`,
  `automation-2-production-policy.md`, `automation-2-updated-prompt.md`,
  `AUTOMATION-2-FILE-MAP.md`, `automation-2-current-state.md`, package README,
  INDEX, Daily Quality Loop, live Automation, and Automation memory
- validation: gate regressions, normalization rejection, package failure on the
  current blank-band artifact, prompt synchronization, protected Automation
  fields, Python syntax, and whitespace checks passed
- counter_reset: yes

## 2026-08-02 — Pacarana clean Quality Run

Daily Quality Loop
- issue: none; both language posters passed direct-source, anatomy, text,
  composition, phone-size, sidecar, X, and package QA on their first generation
- priority: none
- tags: #quality-run-clean
- cause: scientific-name-first duplicate screening, a stable seated pose with
  separate limb paths, and first-prompt ASCII spacing kept the run aligned
- next_action: package closed as `completed, local-ready`
- tomorrow_change: keep the current gates and prioritize an Ocean/Global or
  otherwise underrepresented region without repeating South America

## 2026-08-02 — Pacarana assessment-year correction

Daily Quality Loop
- issue: the official species page and assessment PDF showed a 1 March 2016
  assessment date while the poster footer used the 2017 publication/release year
- priority: fact-risk
- tags: #assessment-year-drift
- cause: the initial official status-change table exposed release timing but not
  the field-level assessment date, and its year was used before stronger official
  evidence arrived
- next_action: corrected all bilingual Copy Lock, poster, posting, source, and
  state artifacts to assessment year 2016; retained publication year 2017 in
  source context and preserved the supplied official evidence with hashes
- tomorrow_change: treat a status-change-table year as publication/release only;
  reopen Copy Lock whenever field-level official assessment evidence arrives

## 2026-08-02 — Pacarana superseded-image cleanup

Daily Quality Loop
- issue: four obsolete 2017-footer PNGs remained after the accepted 2016-footer
  correction
- priority: cleanup
- tags: #rejected-image-cleanup
- cause: superseded images were retained as a temporary evidence trail during
  correction QA
- next_action: moved exactly those four PNGs to the Windows Recycle Bin, kept
  the four canonical images and official evidence, synchronized documentation,
  and reran canonical package QA
- tomorrow_change: after a user accepts the corrected pair, offer reversible
  cleanup of superseded images once canonical and evidence assets are protected

## 2026-08-03 — Antarctic Fur Seal extra-card-text correction

Daily Quality Loop
- issue: the first Japanese poster added unrequested explanatory paragraphs to
  all three observation cards despite an exact six-line Copy Lock
- priority: publish-blocker
- tags: #image-text-error
- cause: the generation followed the illustrated-card concept but elaborated
  the card copy beyond the locked labels
- next_action: used the one allowed targeted text-only retry; removed every
  extra paragraph while preserving the accepted full canvas, anatomy, habitat,
  card art, and six locked lines
- tomorrow_change: keep every first prompt explicit that each card contains only
  its number, one locked label, and one spot illustration, with no explanatory
  paragraph or replacement text

## 2026-08-03 — Antarctic Fur Seal hind-flipper and card-layout remake

Daily Quality Loop
- issue: the previously canonical bilingual pair showed the far hind flipper in
  both the hero and card 3 as if it began independently from the middle abdomen;
  narrow accidental gaps between card borders also fragmented the composition
- priority: publish-blocker
- tags: #species-identity-drift
- cause: the original diagonal walking pose obscured the rear pelvis/tail-base
  relationship, while card borders were placed close enough to create slits
  instead of deliberate background channels
- next_action: rejected and preserved all four prior canonical/posting PNGs,
  generated both replacements from text-only fresh 2:3 canvases, exposed the
  paired hind-flipper origins in a stable rear three-quarter stance, and spaced
  three body-aligned cards across one continuous shoreline ground
- tomorrow_change: for rear-limb-sensitive body plans, inspect every hero and
  complete-animal card from pelvis/tail base to both hind-flipper endpoints, and
  reject any card spacing that reads as a hairline gap or narrow wedge

## 2026-08-03 — Antarctic Fur Seal rejected-image cleanup

Daily Quality Loop
- issue: five rejected PNGs remained after the replacement bilingual pair was
  accepted and fully validated
- priority: cleanup
- tags: #rejected-image-cleanup
- cause: failed generations were retained temporarily as an audit trail during
  anatomy and composition review
- next_action: moved exactly five explicitly named rejected PNGs to the Windows
  Recycle Bin, preserved the four canonical poster PNGs, removed stale README
  links, and reran canonical package QA
- tomorrow_change: after user acceptance and canonical validation, offer a
  recoverable cleanup of failed images while preserving evidence and posting
  assets

## 2026-08-04 — Greater Hog Badger localized text corrections

Daily Quality Loop
- issue: the first Japanese poster substituted one title glyph, and the first
  English companion inserted a space before the footer colon
  priority: publish-blocker
  tags: #verbatim-glyph-drift
  cause: dense generated typography drifted at two localized glyph boundaries
  even though the locked six-line copy and English spacing were explicit
  next_action: used each language's one allowed targeted text-only retry while
  preserving the accepted full canvas, anatomy, habitat, card art, and layout
  tomorrow_change: spell unfamiliar Japanese titles character by character in
  the first prompt while retaining the existing English punctuation invariants

## 2026-08-04 — Greater Hog Badger official-evidence synchronization

Daily Quality Loop
- issue: the package retained an unavailable-record caveat and superseded IUCN
  record ID after the official amended assessment became directly available
  priority: publish-blocker
  tags: #official-evidence-sync #assessment-year-drift
  cause: the initial Evidence Lock used the 2016-1 status-change table while
  the field-level assessment record could not be rendered
  next_action: preserved the official PDF and screenshot; synchronized the 2015
  assessment date, 2016 original publication, 2024 amendment context, current
  record ID, source replies, sidecars, README, INDEX, and current state
  tomorrow_change: before closing Evidence Lock, retry the direct record route
  once and distinguish assessment date from original and amended publication

## 2026-08-05 — Maned Rat user-selected visual and Copy Lock synchronization

Daily Quality Loop
- issue: the first Japanese poster had the strongest species-specific authored
  composition, while later attempts improved mechanical details but weakened
  the preferred overall visual; its footer punctuation differed semantically
  trivially from the original Copy Lock
  priority: subjective visual choice
  tags: #user-visual-choice #verbatim-glyph-drift
  cause: the correction loop optimized isolated anatomy and punctuation signals
  after the initial poster had already achieved the user's preferred narrative
  composition
  next_action: accepted the exact user-supplied first PNG, re-locked the
  Japanese footer to its visible punctuation, synchronized main post and ALT,
  then generated the English companion from that accepted visual reference
  tomorrow_change: when the user explicitly selects a stronger source-gate-
  passing variant, treat equivalent punctuation as a Copy Lock decision and
  synchronize all public surfaces once before companion generation

## 2026-08-05 — Maned Rat official-evidence spelling correction

Daily Quality Loop
- issue: the official IUCN assessment was initially missed because its species
  record is registered under *Lophiomys imhausi*, while the current MDD accepted
  name is *Lophiomys imhausii*
- priority: publish-blocker
- tags: #topic-alias-duplication #official-evidence-sync
- cause: the direct evidence route did not complete the taxonomy-source
  incorrect-subsequent-spelling search before the unavailable conclusion
- next_action: visually checked and preserved the official species-page
  screenshot and seven-page PDF; restored Global LC assessed 31 January 2016
  across Copy Lock, prompts, X sets, sidecars, README, INDEX, and current state;
  retained the already-correct canonical posters without regeneration
- tomorrow_change: search IUCN under the accepted name plus every taxonomy-
  source synonym and incorrect subsequent spelling before using the official
  no-assessment route

Improvement Resolution
- tag: #topic-alias-duplication
- count_since_last_fix: 2
- threshold: 2
- improvement_applied: added an accepted-name, historical-spelling, and English-
  alias IUCN search gate before any official-unavailable conclusion
- files_changed: automation-2-production-policy.md,
  automation-2-current-state.md, daily-quality-loop.md
- validation: the supplied official page and PDF resolve under *Lophiomys
  imhausi* / `Crested Rat` and confirm record e.T12308A22368581
- counter_reset: yes

## 2026-08-05 — Maned Rat rejected-image cleanup and English-alias correction

Daily Quality Loop
- issue: three rejected Japanese PNGs remained after acceptance, and the IUCN
  lookup was also delayed because its English name `Crested Rat` differs from
  the public package name `Maned Rat`
- priority: cleanup
- tags: #rejected-image-cleanup #topic-alias-duplication
- cause: failed generation artifacts were retained for audit, while the first
  alias-search improvement covered scientific spellings but not English common-
  name variants
- next_action: moved exactly three explicitly rejected PNGs to the Windows
  Recycle Bin, preserved the four canonical poster PNGs and official evidence,
  removed stale artifact references, and expanded the IUCN search gate to
  English common-name aliases
- tomorrow_change: complete scientific-name, historical-spelling, and English-
  alias searches before declaring an official IUCN route unavailable; after
  user acceptance, offer recoverable cleanup of rejected visual artifacts

## 2026-08-06 — Southern Marsupial Mole Rescue Run

Daily Quality Loop
- issue: both source-gate-passing Japanese generations showed only two
  traceable limbs on the dominant hero; the first also duplicated observation
  label 1 outside its card
- priority: publish-blocker
- tags: #species-identity-drift #duplicate-copy-placement
- cause: the underground side-on silhouette repeatedly hid the far-side limbs,
  while the first composition treated the habitat claim as both a subtitle and
  card copy despite the six-line lock
- next_action: preserved exactly two rejected Japanese PNGs under explicit
  filenames, stopped before English generation, and marked the active package
  `needs review` under Rescue Run
- tomorrow_change: resume the same package; do not use rejected pixels as an
  edit target or reference, and require a user decision before any fresh-canvas
  attempt beyond the retry limit

## 2026-08-06 — Southern Marsupial Mole official-date and diagnostic-anatomy correction

Daily Quality Loop
- issue: the package used the 2016 publication/citation year as the public
  assessment year, and visual QA focused on simultaneous limb visibility while
  missing a plug-like face, incorrect forefoot digits, and undersized claws
- priority: fact-risk
- tags: #assessment-year-drift #diagnostic-anatomy-priority
- cause: the first evidence route exposed the category and release year but not
  the field-level assessment date; the visual checklist treated generic limb
  inventory as more important than this species' nasal shield and two-claw
  split-spade forefeet
- next_action: preserved the user-supplied official PDF and screenshot; changed
  every package footer to assessed year 2014; re-locked observation 2 to the two
  huge foreclaws; rewrote visual guidance around nasal shield, digits III/IV,
  and three subordinate digits; recycled exactly two failed PNGs
- tomorrow_change: require direct `Date Assessed` evidence before any dated
  footer and rank diagnostic facial/paw architecture above generic visible-limb
  counting for difficult fossorial species

Improvement Resolution
- tag: #assessment-year-drift
- count_since_last_fix: 2
- threshold: 2
- improvement_applied: publication/citation years can no longer substitute for
  an unavailable field-level assessment year; Evidence Lock remains unresolved
  and `needs review` until `Date Assessed` is confirmed
- files_changed: automation-2-production-policy.md,
  automation-2-current-state.md, daily-quality-loop.md
- validation: corrected Southern Marsupial Mole Copy Lock passes pre-image QA;
  bilingual X-format validation and `git diff --check` pass
- counter_reset: yes

## 2026-08-06 — Southern Marsupial Mole visual retirement

Daily Quality Loop
- issue: fresh Japanese generation, a localized face correction, and the
  English companion still converted the species' diagnostic nasal shield and
  digit III/IV digging claws into generic mole, pig-nose, or tusk-like forms
- priority: publish-blocker
- tags: #species-identity-drift #diagnostic-anatomy-priority
- cause: the topic depends on a rare combination of facial and forefoot anatomy
  that prose-only Image Gen prompting did not preserve reliably; earlier QA
  also over-weighted how many limbs were visible instead of whether the face,
  digit hierarchy, and claw origins identified the species
- next_action: retired the package as `incomplete`, recycled exactly four failed
  Japanese workspace PNGs, kept zero package PNGs, and did not import the failed
  English output
- tomorrow_change: screen visually high-risk candidates for a usable
  authoritative reference before topic lock; reject prose-only topics whose
  identity depends on rare face-plus-digit architecture

Improvement Resolution
- tag: #species-identity-drift
- count_since_last_fix: 3
- threshold: 3
- improvement_applied: added a pre-lock visual-viability gate requiring a
  usable reference or reliably represented body plan for rare diagnostic anatomy
- files_changed: automation-2-production-policy.md,
  automation-2-current-state.md, daily-quality-loop.md
- validation: package image count is zero, rejected workspace links are removed,
  the retired package is not active, and `git diff --check` passes
- counter_reset: yes

## 2026-08-06 — Southern Marsupial Mole user-reference revisit

Daily Quality Loop
- issue: one user-authorized fresh generation used the supplied anatomy-and-
  pose sketch and improved the body axis, forefoot placement, and dominant-claw
  scale, but still rendered a round pig-like nasal disc and left the three
  subordinate digits on each hero forefoot unresolved
- priority: publish-blocker
- tags: #species-identity-drift #diagnostic-anatomy-priority
- cause: the rough reference successfully constrained pose but did not provide
  a literal close-up nasal-shield silhouette or fully labeled digit topology;
  the generator's generic two-nostril mole/pig prior remained stronger
- next_action: rejected the Japanese result, stopped before English generation,
  kept package image count at zero, and stopped after the exact cache file could
  not be sent to the Recycle Bin because of sandbox permissions
- tomorrow_change: for rare face-plus-digit anatomy, distinguish a useful pose
  map from a sufficient identity reference; require a literal nasal-shield
  close-up and labeled five-digit forefoot view before another manual revisit

## 2026-08-06 — Southern Marsupial Mole photo-informed sketch revisit

Daily Quality Loop
- issue: five anatomy photographs corrected the prior undersized-shield model,
  but the sketch-style generation converted one broad nasal pad into three
  stacked armour-like lobes and again omitted clear subordinate forefoot digits
- priority: publish-blocker
- tags: #species-identity-drift #diagnostic-anatomy-priority
- cause: synthesizing several front and side views made the generator treat
  shallow surface divisions as repeated anatomical segments
- next_action: rejected the Japanese preview, stopped before English generation,
  kept package image count at zero, and changed Visual Lock to exactly one
  continuous pad with at most one shallow crease and no stacked lobes
- tomorrow_change: do not blend multiple ambiguous reference views directly for
  rare anatomy; require one user-approved simplified composite that fixes the
  shield continuity and five-digit topology before any further manual retry

Improvement Resolution
- tag: #diagnostic-anatomy-priority
- count_since_last_fix: 3
- threshold: 3
- improvement_applied: exact one-pad continuity and anti-segmentation constraints
  were added to the package Visual Lock and Japanese prompt
- files_changed: sources-qa.md, image-prompt-ja.md, README.md,
  automation-2-current-state.md, daily-quality-loop.md
- validation: corrected Copy Lock passes pre-image QA; package image count remains zero
- counter_reset: yes

## 2026-08-07 — Southern Marsupial Mole user-selected recovery

Daily Quality Loop
- issue: a source-gate-passing, coherent Japanese poster remained retired after
  anatomy-focused review, but the user later compared the localized variants
  and explicitly selected that earlier poster as the final visual
- priority: completion-recovery
- tags: #user-selected-poster #selected-poster-preservation
- cause: the prior review treated stylized nasal-pad surface relief as a hard
  blocker after the user had already shifted priority toward the overall face,
  claw scale, and authored poster coherence
- next_action: imported the exact user-selected Japanese source, generated the
  English companion from it as a reference on the first attempt, normalized
  both languages, synchronized eight sidecars, and completed full QA
- tomorrow_change: when a user explicitly selects a source-gate-passing poster
  after informed comparison, preserve it as canonical and do not regenerate it
  merely to optimize one isolated visual detail

## 2026-08-07 — Southern Marsupial Mole cache cleanup audit

Daily Quality Loop
- issue: the package was already clean, but nine rejected or superseded PNGs
  remained in the thread-level Image Gen cache after the user reconfirmed the
  final Japanese and English pair
- priority: housekeeping
- tags: #artifact-cleanup
- cause: Image Gen cache storage is outside the writable workspace boundary;
  the Windows Recycle Bin call was denied as an unauthorized operation
- next_action: stopped after the first exact-target failure, preserved the two
  accepted cache images and all four canonical package PNGs, and recorded the
  nine pending cache targets
- tomorrow_change: perform cache cleanup only in an approval-enabled context;
  never replace a denied Recycle Bin operation with a stronger deletion method

## 2026-08-07 — Southern Marsupial Mole cache cleanup completed

Daily Quality Loop
- issue: nine rejected or superseded PNGs remained in the thread Image Gen
  cache after the accepted bilingual pair was finalized
- priority: housekeeping
- tags: #artifact-cleanup #selected-poster-preservation
- cause: the first exact Recycle Bin attempt ran without permission to mutate
  the cache directory and correctly stopped
- next_action: revalidated all 11 cache PNGs by SHA-256, protected the two
  hashes matching the accepted direct posters, and moved exactly nine other
  regular PNGs to the Windows Recycle Bin with approval
- tomorrow_change: preserve accepted cache hashes explicitly before any
  approval-enabled cleanup and verify that only accepted cache images remain

## 2026-08-07 — Jade Vine Quality Run completed

Daily Quality Loop
- issue: the latest-eight completed classification rotation had become
  Mammals 8/8, leaving every other editorial group absent
- priority: editorial-diversity
- tags: #topic-classification-drift #rotation
- cause: recent evidence-ready selections repeatedly favored mammals
- next_action: screened a non-mammal slate, selected an evidence-ready Plant,
  and completed the bilingual package with first-pass direct posters
- tomorrow_change: continue preferring an absent non-mammal group other than
  Plants when evidence, naming, and visual identity gates remain strong

## 2026-08-08 — Sea Angel Quality Run completed

Daily Quality Loop
- issue: the first Japanese feeding card rendered the sea angel's short mouth
  cones as three long tube-like structures even though the calm hero, Copy
  Lock, and overall under-ice composition were already strong
- priority: localized-visual-accuracy
- tags: #diagnostic-anatomy-priority #selected-poster-preservation
- cause: a small side-view feeding inset compressed the far-side cone cluster
  and exaggerated the visible near-side structures into tubes
- next_action: used the one allowed localized edit to shorten the visible
  structures into a near-side cluster of conical mouth parts, preserved the
  accepted hero and full canvas, then completed the English companion on its
  first generation
- tomorrow_change: for small paired or clustered feeding anatomy, prompt the
  intended viewing angle and visible-versus-occluded structures explicitly in
  the first generation instead of relying on a total-count instruction alone

## 2026-08-08 — Sea Angel card-3 Rescue Run completed

Daily Quality Loop
- issue: user review showed that the accepted feeding card kept the head closed
  and projected three beak-like structures from the face instead of opening the
  anterior oral folds and showing six internally originating buccal cones
- priority: material-anatomy-correction
- tags: #diagnostic-anatomy-priority #visual-acceptance-withdrawal
- cause: the earlier review checked cone length and apparent clustering but did
  not verify the opening action, anatomical origin, bilateral pair count, and
  completeness of the mechanism animal as one combined acceptance gate
- next_action: rebuilt Japanese from a fresh text-only 2:3 canvas, rebuilt the
  English companion from the corrected accepted Japanese art direction, and
  used only one eligible localized fit correction per language
- tomorrow_change: for internal feeding structures, require the prompt and
  visual checklist to verify opening tissue, inside-to-outside origin, exact
  bilateral count, and a complete mechanism animal before accepting the card

## 2026-08-08 — Sea Angel head-apex research and Rescue Run pause

Daily Quality Loop
- issue: the revised feeding card still opened a large circular cavity across
  the face instead of placing the mouth at the top/front head apex; after web
  research corrected the anatomy, the bounded fresh retry visibly cramped the
  card explanations and broke their integration with the illustrations
- priority: incomplete-publish-blocker
- tags: #diagnostic-anatomy-priority #duplicate-copy-placement
  #visual-acceptance-withdrawal
- cause: the earlier anatomy gate checked opening, origin, and cone count but
  not the exact external aperture position; the retry then optimized anatomy
  without preserving comfortable card-copy margins as an equally hard gate
- next_action: withdrew completion, kept both fresh candidates unpromoted,
  paused before English production, moved the package out of the completed
  rotation, and added separate hidden-anatomy and card-typography gates to the
  production policy
- tomorrow_change: settle aperture position, opening direction, internal
  origin, bilateral count, intact surrounding body, and card-copy margins
  together before accepting any full poster

Improvement Resolution
- tag: #diagnostic-anatomy-priority
- count_since_last_fix: 3
- threshold: 3
- improvement_applied: added a five-property hidden-anatomy evidence gate and
  independent card-typography acceptance check
- files_changed: automation-2-production-policy.md, Sea Angel evidence and
  prompts, README, INDEX, current state, Daily Quality Loop, and Automation
  memory
- validation: both rejected fresh sources passed exact-2:3 mechanical gates;
  editorial rejection and incomplete state were recorded; pre-image Copy Lock
  QA and whitespace checks passed
- counter_reset: yes

## 2026-08-08 — Sea Angel user-reference Rescue Run completed

Daily Quality Loop
- issue: text-only anatomy instructions repeatedly produced lateral cones, a
  circular face cavity, cropped mechanism anatomy, or cramped card copy
- priority: user-reference-resolution
- tags: #diagnostic-anatomy-priority #selected-poster-preservation
- cause: the hidden feeding mechanism needed both a simple topology reference
  and real-animal references for cone thickness, curvature, compact origin, and
  organic asymmetry
- next_action: used the user's diagnostic sketch and two feeding photographs as
  references only, generated a fresh Japanese poster with one complete card-3
  animal and six thick countable cones, promoted it after explicit user
  approval, then generated the English companion from the accepted composition
- tomorrow_change: when a hidden mechanism remains wrong after the bounded
  retry, preserve rejected sources and use a deliberate user-supplied topology
  plus real-anatomy reference set before any fresh continuation

## 2026-08-09 — Madagascan Big-headed Turtle Quality Run completed

Daily Quality Loop
- issue: the first selection slate included Lord Howe Island Stick Insect even
  though that species already had a completed package
- priority: duplicate-topic-prevention
- tags: #duplicate-topic-gate #selection
- cause: the candidate entered the evidence slate before its accepted
  scientific name was checked against both INDEX and package folders
- next_action: rejected the duplicate before topic lock, screened an assessed
  Reptiles replacement, and completed the turtle package with first-pass
  Japanese and English direct posters
- tomorrow_change: run exact accepted-name and package collision checks as soon
  as each candidate enters the slate, before deeper source review

## 2026-08-10 — Blue-billed Curassow Quality Run completed

Daily Quality Loop
- issue: none
- priority: none
- tags: none
- cause: candidate collision checks, Evidence Lock, Copy Lock, and the initial visual-identity prompt all worked as intended
- next_action: completed the bilingual package with first-pass Japanese and English direct posters and all final validators passing
- tomorrow_change: keep the exact-name collision check and first-prompt localized-cere constraint; continue preferring absent groups when the editorial mission and hard gates remain strong

## 2026-08-11 — Itasenpara Bitterling Quality Run completed

Daily Quality Loop
- issue: the official IUCN species-page body could not be directly rendered even though the current category and field-level assessment date were available through an IUCN-linked FishBase record and the official IUCN assessment-change table
- priority: evidence-route-caution
- tags: #IUCN-unavailable #assessment-year-drift
- cause: the official species page was blocked at the browser permission boundary; no alternate browser or bypass route was used
- next_action: recorded the access boundary, cross-checked Global EN and 7 December 2017, kept the Japanese national category separate, and completed first-pass bilingual posters with all final QA passing
- tomorrow_change: prefer a directly inspectable official assessment page or PDF during candidate screening when an equally unfamiliar, well-named, visually viable topic is available; keep linked cross-check wording explicit when the species page body is unavailable

## 2026-08-11 — Itasenpara official IUCN evidence synchronized

Daily Quality Loop
- issue: the completed package still carried an official-page-unavailable caveat after the user supplied the matching official species-page capture and 10-page assessment PDF
- priority: evidence-route-caution resolved
- tags: #official-evidence-sync #assessment-year-drift
- cause: the direct official assessment record became inspectable only after the initial local-ready closeout
- next_action: verified Global EN B2ab(ii,iii,v), assessment date 7 December 2017, publication year 2019, and record `e.T213A116034178`; preserved both official artifacts and synchronized README, Sources QA, INDEX, current state, bilingual source replies, and source sidecars without regenerating the already-correct posters
- tomorrow_change: when stronger official evidence arrives after closeout, reopen Evidence Lock once, distinguish assessment date from publication year, and synchronize every public source surface before rerunning package QA

## 2026-08-12 — Table Mountain Ghost Frog Quality Run completed

Daily Quality Loop
- issue: the first Japanese source and its English companion both hid the left hind foot behind the frog's broad dorsal silhouette even though all four limb origins and paths had been requested
- priority: species-identity correction
- tags: #species-identity-drift #limb-topology
- cause: the general limb-separation rule did not explicitly require both hind-foot endpoints to remain outside a broad torso silhouette in a dorsal three-quarter pose
- next_action: rejected both initial sources, preserved them as named audit artifacts, used one fresh-canvas retry per language, and accepted only posters with four attached limbs and both hind feet fully visible outside the torso
- tomorrow_change: for broad-bodied quadrupeds viewed dorsally or in dorsal three-quarter, require both complete hind feet beyond the outer torso silhouette in the first prompt and visual gate

Improvement Resolution
- tag: #species-identity-drift
- count: 3
- threshold: 3
- improvement: added the explicit broad-torso hind-foot endpoint rule to `automation-2-production-policy.md` and synchronized both accepted-language prompt records
- files_changed: automation-2-production-policy.md, bilingual image prompts, package README, INDEX, current state, Daily Quality Loop, and Automation memory
- validation: both accepted direct sources pass exact 2:3/full-canvas QA; canonical PNGs, bilingual X format, full package, sidecars, full-size, phone-size, and whitespace QA pass
- counter_reset: yes

## 2026-08-12 — Table Mountain Ghost Frog official IUCN evidence synchronized

Daily Quality Loop
- issue: the initial package used the 2025 publication year as the public IUCN footer year because the field-level assessment date had not yet been directly inspected
- priority: evidence correction
- tags: #official-evidence-sync #assessment-year-drift
- cause: the specialist reassessment notice identified the 2025 Red List release but did not expose the formal `Date Assessed` field used by the public-footer policy
- next_action: verified the user-supplied official 12-page PDF and matching species-page capture, locked Global EN B1ab(iii), 9 April 2024 assessment, 2025 publication, and record `e.T9773A247846769`; corrected both poster footers with localized edits and synchronized Copy Lock, prompts, X blocks, sidecars, README, Sources QA, INDEX, current state, and Automation memory
- tomorrow_change: when an official release notice and field-level assessment page are not both directly inspectable, keep assessment year unresolved until the PDF or `Last assessed` field is confirmed; never infer the public footer year from the Red List release year

## 2026-08-12 — Table Mountain Ghost Frog rejected-image cleanup

Daily Quality Loop
- issue: two anatomy-rejected direct sources and four superseded 2025-footer source/posting PNGs remained after the corrected package passed final QA
- priority: exact-target cleanup
- tags: #rejected-image-cleanup #selected-poster-preservation
- cause: rejected and superseded images were retained temporarily during visual and official-evidence correction
- next_action: protected the four corrected canonical PNGs and two official evidence files, enumerated six exact regular PNG targets, verified no links or directories, and moved only those six files to the Windows Recycle Bin at the user's request
- tomorrow_change: after canonical and evidence QA passes, offer one exact-target recoverable cleanup instead of leaving rejected assets indefinitely

## 2026-08-13 — Bekko Tombo user-selected recovery

Daily Quality Loop
- issue: a localized leg-topology correction added stiff free leg shapes and weakened the original poster's natural four-wing composition without producing a clearly better whole
- priority: subjective visual recovery
- tags: #selected-poster-preservation #species-identity-drift
- cause: the correction optimized isolated leg traceability after the initial source had already achieved the strongest species-specific silhouette, exact copy, three illustrated cards, and authored wetland composition
- next_action: verified the user's selected PNG was byte-identical to the initial source, promoted that exact poster without pixel alteration, preserved the rejected retry, and completed the English companion on its first generation
- tomorrow_change: for perched insects, reserve six-leg readability through the first pose and perch geometry; when an informed user explicitly selects a source-gate-passing stronger whole, preserve that exact source before companion production

## 2026-08-13 — Bekko Tombo fresh rebuild stopped

Daily Quality Loop
- issue: renewed review found the earlier accepted poster anatomy unsafe, while both a new anatomy-led canvas and one final composition-from-scratch canvas still produced materially wrong leg or wing topology
- priority: incomplete-publish-blocker
- tags: #diagnostic-anatomy-priority #rejected-image-cleanup
- cause: repeated prompt constraints did not reliably produce a naturally perched six-legged dragonfly with four unambiguous attached wings
- next_action: stopped the regeneration loop, withdrew the prior bilingual pair, moved exactly seven old, superseded, and rejected PNGs to the Windows Recycle Bin, preserved official evidence and all text assets, and marked the package `incomplete, Rescue Run`
- tomorrow_change: do not resume with another denser prompt; require a deliberately different visual route anchored by a reliable real-anatomy reference or leave the topic incomplete

## 2026-08-13 — Bekko Tombo reference-led Rescue attempt

Daily Quality Loop
- issue: a user sketch offered a useful natural leg gesture but contained a broken wing, while real photographs were needed to control species and four-wing anatomy
- priority: incomplete-publish-blocker
- tags: #diagnostic-anatomy-priority #reference-role-separation
- cause: the first reference-led source improved the perch grip but exposed only three unambiguous hero wings; the one real-photo-only retry restored four wings but overlapped the six legs and drifted footer punctuation
- next_action: rejected and preserved both exact-2:3 Japanese candidates, stopped before English production, and kept the package `incomplete, Rescue Run`
- tomorrow_change: if resumed, establish a clean anatomy reference or topology sketch that simultaneously fixes four wing roots and six thorax-to-perch leg paths before attempting an integrated poster

## 2026-08-13 — Bekko Tombo user-selected reference recovery completed

Daily Quality Loop
- issue: further regeneration cost was no longer proportionate after the reference-led retry restored four clear marked wings but retained a naturally overlapped leg cluster
- priority: informed user visual selection
- tags: #selected-poster-preservation #reference-role-separation
- cause: the integrated field-note composition and four-wing species identity were strong, while strict six-path leg traceability remained difficult at the chosen three-quarter resting angle
- next_action: verified the user-supplied selection was byte-identical to the saved retry, promoted that exact Japanese source, accepted one English companion under the same leg-overlap allowance, normalized four canonical PNGs, recycled the unused three-wing candidate, synchronized ALT and package records, and closed `completed, local-ready`
- tomorrow_change: preserve explicit user-selected visual tradeoffs in QA records and stop spending generation budget once the user accepts a source-safe, coherent whole

## 2026-08-14 — Kipunji official IUCN evidence synchronized

Daily Quality Loop
- issue: the initial Kipunji public footer used the 2019 publication year before the official field-level assessment date became directly inspectable
- priority: evidence correction
- tags: #official-evidence-sync #assessment-year-drift
- cause: the citation year was treated as the assessment year until the user-supplied official PDF and Red List page capture exposed `Date Assessed: 20 March 2018`
- next_action: locked Global EN and assessment year 2018, preserved both official artifacts, synchronized public/source surfaces, and corrected only the final footer-year digit in the accepted bilingual artwork
- tomorrow_change: require a directly inspected assessment-date field before locking any dated public IUCN footer

## 2026-08-15 — Tea-tree Fingers Quality Run completed

Daily Quality Loop
- issue: the first Japanese poster rendered the fungus as raised glove-like cylinders rather than a low flattened branch-clasping stroma
- priority: species-identity correction
- tags: #species-identity-drift #growth-form
- cause: the first prompt did not separately gate substrate attachment, profile height, lobe geometry, and false glove-like silhouettes for a sessile organism
- next_action: rejected the first source, generated one fresh-canvas retry with the documented low flattened growth form, completed the English companion, and added a sessile-organism growth-form gate to production policy
- tomorrow_change: for sessile organisms, lock substrate attachment, relative scale, profile, surface, lobe geometry, and false silhouettes before the first generation

## 2026-08-16 — Jellyfish Tree Quality Run completed

Daily Quality Loop
- issue: the English footer correction redrew the full canvas despite a localized spacing instruction
- priority: poster-preservation
- tags: #localized-text-repair #selected-poster-preservation
- cause: the generative edit reinterpreted accepted artwork outside the footer
- next_action: rejected the broad edit and used a verified footer-only deterministic repair
- tomorrow_change: check global pixel drift immediately after localized edits and route broad redraws to the bounded text-safe repair

## 2026-08-16 — Jellyfish Tree official IUCN evidence synchronized

Daily Quality Loop
- issue: the local-ready package retained a fallback 2007 IUCN footer after the current 2025 official assessment became directly inspectable
- priority: fact-risk
- tags: #official-evidence-sync #old-status-risk
- cause: the initial run could not render the direct IUCN record and locked a Kew/CBD fallback route that was later superseded by the user-supplied official PDF and page capture
- next_action: verified Global CR C2a(ii), assessment date 12 August 2025, publication year 2025, and record `e.T37781A262047825`; preserved both official artifacts, synchronized public and evidence text surfaces, and changed only the footer year pixels in the accepted bilingual artwork
- tomorrow_change: when stronger official evidence arrives after local-ready closeout, reopen Evidence Lock and scan every public, sidecar, image, INDEX, and state surface for the superseded record before final QA

## 2026-08-17 — Automation state file-identity repair

Daily Quality Loop
- issue: `automation-2-current-state.md` and `daily-quality-loop.md` remained individually unwritable even though sibling files were writable and both targets had normal attributes and Modify-capable ACLs
- priority: ops-friction resolved
- tags: #workflow-friction #file-identity-repair
- cause: stale file-specific sandbox authorization identity rather than a broad ACL, ownership, read-only, or sharing-lock problem
- next_action: protected original content and SHA-256 hashes, rebuilt both files as new filesystem objects, replaced only the exact two targets with backups retained, and verified new write handles plus Jellyfish Tree state synchronization
- tomorrow_change: if the same signature recurs, use one exact-target backup-and-recreate repair; do not broaden ACLs or change ownership

## 2026-08-17 — Jellyfish Tree rejected-image cleanup

Daily Quality Loop
- issue: two explicitly rejected English audit PNGs remained in the completed package after the canonical bilingual pair passed final QA
- priority: recoverable artifact cleanup
- tags: #rejected-image-cleanup #selected-poster-preservation
- cause: the missing-space source and broad generative edit were retained temporarily while the localized footer-only repair and official 2025 evidence correction were verified
- next_action: protected the four canonical PNGs and evidence assets, verified the two exact rejected paths and hashes, moved only those files to the Windows Recycle Bin, and confirmed four canonical PNGs with zero rejected PNGs remaining
- tomorrow_change: after a localized repair passes pixel and package QA, offer one exact-target recoverable cleanup instead of retaining rejected audit art in `images/`

## 2026-08-17 — Jellyfish Tree GitHub closeout

Daily Quality Loop
- issue: the corrected and cleaned package was complete locally but had not yet been published to the repository remote
- priority: publication closeout
- tags: #github-closeout #remote-verification
- cause: GitHub publication remained intentionally separate from the no-approval Quality Run and the later file-identity repair
- next_action: committed the scoped package and synchronized workflow records as `2c9633d`, pushed that commit directly to `origin/master`, verified the remote ref, and synchronized the package, INDEX, and current state to `completed, published`
- tomorrow_change: keep future Quality Runs at `completed, local-ready` until an explicitly approved direct-push closeout verifies the remote branch

## 2026-08-17 — Tokashiki Freshwater Crab Quality Run completed

Daily Quality Loop
- issue: the direct IUCN record UI returned an unreadable body despite the specific global record being available by URL
- priority: source-access caveat contained
- tags: #source-access-caveat #assessment-year-verification
- cause: the IUCN web interface did not render a readable record body in this environment, so the primary record could not itself expose field-level text during this run
- next_action: retained the direct record URL and identifier `134902`, corroborated Global EN and 2015 with Japanese Ministry of the Environment and Okinawa Prefecture materials, kept local categories out of public copy, then completed first-pass bilingual posters and full QA
- tomorrow_change: when a direct IUCN record is temporarily unreadable, document the limitation, corroborate only with strong official sources, and retry the record before any later status change

## 2026-08-17 — Tokashiki Freshwater Crab official IUCN correction

Daily Quality Loop
- issue: the local-ready package used 2015 as the global IUCN assessment year after a Japanese source's 2015-list context was treated as field-level assessment evidence
- priority: fact-risk resolved
- tags: #official-evidence-sync #assessment-year-drift
- cause: the live IUCN UI was unreadable during the initial run, and the assessment's own Date Assessed, Year Published, criteria, and full assessment identifier were not directly inspected before Copy Lock
- next_action: used the supplied official PDF and matching current-page capture to lock Global EN under B1ab(iii)+2ab(iii), assessed and published 2008 as `T134902A4033497`; preserved both evidence artifacts and four superseded 2015 PNGs, then synchronized all public/package/state records with a bounded footer-only text-safe repair
- tomorrow_change: never promote a list context, PDF copyright year, or taxon-page numeric route into a public assessment year; require the assessment's own date fields and full assessment ID before Copy Lock

## 2026-08-18 — Tokashiki Freshwater Crab GitHub closeout

Daily Quality Loop
- issue: the corrected package was complete locally but had not yet been published to the repository remote
- priority: publication closeout
- tags: #github-closeout #remote-verification
- cause: GitHub publication remained intentionally separate from the Quality Run and later official-evidence correction
- next_action: committed the scoped package and synchronized workflow records as `a2d9066`, published that commit to `origin/master`, verified the remote ref, and synchronized README, INDEX, and current state to `completed, published`
- tomorrow_change: keep future Quality Runs at `completed, local-ready` until an explicitly requested closeout verifies the remote branch before changing published-state metadata

## 2026-08-18 — Günther's Gecko Rescue Run

Daily Quality Loop
- issue: the initial Japanese hero lacked the far forelimb, and the one fresh-canvas retry repeated the same missing-far-forelimb defect on the complete small gecko in card 3
- priority: incomplete-publish-blocker
- tags: #species-identity-drift #card-anatomy #rescue-run
- cause: the full-animal behavior illustration was compressed into a small observation card, leaving insufficient negative space to keep all four limb origins, paths, and endpoints unambiguous
- next_action: preserved both exact-2:3/full-canvas rejected sources, stopped before English production and normalization, and marked the package `needs review`
- tomorrow_change: resume the same package and redesign card 3 around one larger complete small gecko with four traceable limbs before any fresh Japanese generation

## 2026-08-18 — Günther's Gecko official IUCN errata synchronized

Daily Quality Loop
- issue: the package cited the pre-errata assessment ID and DOI even though its Global VU D2 category and 2018 assessment year were correct
- priority: evidence correction
- tags: #official-evidence-sync #record-id-drift #green-status-separation
- cause: the initial evidence route exposed the original assessment record, while the current IUCN page now presents an errata version under `T16926A152274946` and separately displays a Green Status assessment
- next_action: preserved the official errata PDF and matching page capture with verified SHA-256 hashes; synchronized README, Sources QA, INDEX, current state, and bilingual source replies to the current ID and DOI without changing the public VU/2018 footer
- tomorrow_change: when an IUCN page labels a record as an errata version, verify and preserve its current assessment ID and DOI; keep Green Status category/date separate from the Red List threat category and assessment year

## 2026-08-18 — Günther's Gecko user-selected visual recovery

Daily Quality Loop
- issue: anatomy QA incorrectly treated a naturally occluded far-side forelimb as missing, rejected the stronger initial composition, and drove a fresh retry that broke the poster more broadly
- priority: visual-judgment correction
- tags: #selected-poster-preservation #natural-occlusion #card-content
- cause: the rule equated anatomical completeness with simultaneous visibility of every limb instead of testing whether the chosen viewpoint plausibly explains occlusion
- next_action: preserved the user's selected initial source byte-for-byte, revised the production policy to allow natural perspective occlusion, reopened Copy Lock, and replaced the ambiguous scale-mound Card 2 concept with a peer-reviewed communal-nesting observation
- tomorrow_change: trace visible anatomy for plausible attachment and reject only impossible disappearance, duplication, merging, or detachment; never distort a coherent natural pose merely to expose a far-side limb

## 2026-08-18 — Günther's Gecko localized Card 2 edit rejected

Daily Quality Loop
- issue: the targeted Image Gen edit rendered the new communal-nesting Card 2 but redrew the selected hero, habitat, and surrounding composition
- priority: selected-poster-preservation
- tags: #localized-card-repair #global-redraw #selected-poster-preservation
- cause: whole-canvas generative editing did not respect the requested Card 2 boundary even with explicit invariants
- next_action: rejected and preserved the exact-2:3 edit; measured 67.396% changed pixels outside a generous Card 2 exclusion region; kept the user's selected source byte-identical and stopped the generative edit loop
- tomorrow_change: use only a genuinely bounded Card 2-only compositing method that can prove outside-pixel preservation; do not submit the selected whole poster to another generative edit

## 2026-08-18 — Günther's Gecko user-selected completion

Daily Quality Loop
- issue: the communal-nesting Card 2 revision was mechanically valid and factually clearer but had been rejected because the edit redrew much of the wider poster
- priority: explicit-user-selection resolution
- tags: #selected-poster-preservation #user-accepted-exception #local-ready
- cause: the locality metric correctly detected a broad generative redraw, but the user preferred and explicitly accepted that exact result as the final Japanese poster despite its softer rendering
- next_action: promoted the user-accepted 1024x1536 source without further limb or layout edits, generated a first-pass English companion, normalized both languages, synchronized eight sidecars and package records, and completed direct-source, X-format, package, full-size, phone-size, pixel-identity, and whitespace QA
- tomorrow_change: preserve locality metrics as process evidence, but when the user explicitly chooses the resulting whole poster, record the informed exception and stop trying to reconstruct the earlier canvas

## 2026-08-18 — Günther's Gecko GitHub closeout

Daily Quality Loop
- issue: the completed package was local-ready but had not yet been published to the repository remote
- priority: publication closeout
- tags: #github-closeout #remote-verification
- cause: GitHub publication remained intentionally separate from the no-approval Quality Run
- next_action: committed the scoped package and synchronized workflow records as `063b34e`, pushed that commit directly to `origin/master`, verified the remote ref, and synchronized README, INDEX, current state, and Automation memory to `completed, published`
- tomorrow_change: keep future Quality Runs at `completed, local-ready` until an explicitly requested closeout verifies the remote branch before changing published-state metadata

## 2026-08-19 — White-eared Night Heron local-ready completion

Daily Quality Loop
- issue: the accepted Japanese poster rendered the status footer with an ASCII colon and one following space instead of the initially locked fullwidth colon
- priority: quality-drift
- tags: #image-text-error #selected-poster-preservation #local-ready
- cause: mixed-script Image Gen typography normalized the punctuation, and the one bounded footer-edit retry retained that punctuation while redrawing the wider poster
- next_action: rejected and preserved the broader redraw, kept the stronger initial source, reopened Japanese Copy Lock to the factually equivalent visible punctuation, and synchronized copy, prompt, X set, sidecars, Sources QA, README, INDEX, and state before full validation
- tomorrow_change: when meaning and legibility are unchanged, prefer an ASCII colon plus one space in mixed-script Japanese IUCN footer Copy Lock at the first prompt and reserve the retry for material text or visual defects

## 2026-08-19 — White-eared Night Heron English silhouette correction

Daily Quality Loop
- issue: the first English hero passed mechanical checks but its thick neck merged into a deep barrel-shaped chest, making the bird read as a generic squat night heron rather than the relatively lean White-eared Night Heron visible in adult field photographs
- priority: species-identity correction
- tags: #species-identity-drift #user-visual-correction #fresh-canvas-rebuild
- cause: the first visual lock used broad `stocky medium night-heron` and `compact torso` wording, which over-weighted a familiar Black-crowned Night Heron silhouette and hid the target species' narrower neck-to-shoulder transition
- next_action: compared Cornell/Macaulay adult photographs in alert and foraging postures, reopened the English visual-identity gate, preserved the old source as rejected evidence, and generated a fresh 2:3 poster with a slim shallow-S neck, clear sub-head narrowing, lean oval torso, and long coherent legs; then synchronized prompt, ALT, sidecar, README, Sources QA, INDEX, state, and package QA
- tomorrow_change: before prompting anatomy-sensitive birds, lock head-to-neck-to-shoulder proportions from several adult photographs and name the nearest false silhouette explicitly; avoid generic group-shape adjectives that erase species-specific proportions

## 2026-08-19 — White-eared Night Heron official-evidence and bilingual-layout closeout

Daily Quality Loop
- issue: the package still carried an obsolete direct-IUCN-access caveat, and the corrected English poster did not yet share the user-approved Japanese three-card architecture
- priority: official-evidence-sync and bilingual poster coherence
- tags: #official-evidence-sync #bilingual-layout #species-identity
- cause: the original run used a DOI/BirdLife fallback before the user supplied the directly inspectable official assessment PDF and current-page capture; the earlier English correction solved anatomy but preceded approval of the final Japanese left-card/right-hero layout
- next_action: preserved the official PDF and page capture with hashes, replaced the obsolete access caveat with directly confirmed Global NT/C2a(ii)/12 May 2025 evidence, generated a fresh English full-canvas companion with three illustrated cards stacked on the left and a lean hero on the right, preserved the previous acceptable English correction as superseded, and reran direct, X-format, package, sidecar, phone-size, pixel-identity, and whitespace QA
- tomorrow_change: when stronger official evidence or a user-approved bilingual layout arrives during closeout, update only the affected evidence and companion-art surfaces, preserve prior accepted artifacts as superseded, and rerun the smallest complete QA set

## 2026-08-19 — White-eared Night Heron GitHub closeout

Daily Quality Loop
- issue: the completed package remained local-ready after visual and evidence QA
- priority: publication closeout
- tags: #github-closeout #remote-verification
- cause: GitHub publication was intentionally separated from the no-approval Quality Run
- next_action: committed the scoped package and synchronized workflow records as `2d6e9c9`, pushed that commit directly to `origin/master`, verified the remote ref and GitHub commit, then synchronized README, INDEX, current state, and Automation memory to `completed, published`
- tomorrow_change: keep future Quality Runs local-ready until an explicit GitHub closeout verifies the package commit remotely before changing published-state metadata

## 2026-08-20 — Redfin Blue-eye local-ready completion

Daily Quality Loop
- issue: the direct IUCN assessment page and PDF endpoint were identified but blocked by Cloudflare during Evidence Lock
- priority: evidence-access caveat contained
- tags: #source-access-caveat #local-ready
- cause: the IUCN delivery layer did not expose the assessment body in this execution environment even though the exact species route, assessment ID, and DOI were known
- next_action: cross-checked the official DOI and `T19951A123379010` against the current IUCN 2025-2 mirror and an independent exact-DOI citation, disclosed the access caveat in both source replies, and kept national status separate from the global footer
- tomorrow_change: retry the direct assessment once before Copy Lock, then use one explicit bounded partner/fallback record when the official body remains blocked rather than expanding the source set

## 2026-08-20 — Redfin Blue-eye GitHub closeout

Daily Quality Loop
- issue: the completed package remained local-ready after visual and evidence QA
- priority: publication closeout
- tags: #github-closeout #remote-verification
- cause: GitHub publication was intentionally separated from the no-approval Quality Run
- next_action: committed the scoped package and synchronized workflow records as `2cc16f3`, pushed that commit directly to `origin/master`, verified the remote ref at `2cc16f3769f27c4481d256427600350ff3bc76b0`, and synchronized README, INDEX, and current state to `completed, published`
- tomorrow_change: keep future Quality Runs local-ready until an explicitly requested closeout verifies the package commit remotely before changing published-state metadata

## 2026-08-21 — Montseny Brook Newt local-ready completion

Daily Quality Loop
- issue: the direct IUCN assessment body did not render after the single allowed retry, while the exact DOI and assessment ID remained available
- priority: evidence-access caveat contained
- tags: #source-access-caveat #first-pass-visual #local-ready
- cause: the Red List delivery layer did not expose the assessment body in this execution environment
- next_action: cross-checked `T136131A89696462` and its official DOI against the current IUCN-derived record, kept the 2021 assessment year separate from 2022 publication, disclosed the caveat in both source replies, and completed first-pass bilingual posters with direct-source, X-format, package, pixel-identity, full-size, phone-size, sidecar, and whitespace QA
- tomorrow_change: retain the one-retry official-route limit, then use one named current partner record; for low stream animals, keep a diagonal hero and let irregular cards follow the current without covering the silhouette

## 2026-08-21 — Montseny Brook Newt official-evidence synchronization

Daily Quality Loop
- issue: the local-ready package retained an obsolete direct-IUCN-access caveat after the user supplied the matching official assessment PDF and species-page capture
- priority: official-evidence synchronization
- tags: #official-evidence-sync #assessment-date-verification #local-ready
- cause: the initial run could identify the official DOI and record ID but could not render the assessment body directly
- next_action: preserved both official files with SHA-256 hashes, directly confirmed Global and Europe scope, CR under A3ce; E, assessment date 20 August 2021, and publication year 2022, then synchronized README, Sources QA, bilingual source replies, sidecars, INDEX, and current state without changing the already-correct 2021 poster footer
- tomorrow_change: when stronger official evidence arrives after closeout, reopen Evidence Lock once, separate assessment date from publication year, and update only affected evidence and source-copy surfaces before rerunning QA

## 2026-08-21 — Montseny Brook Newt duplicate retirement correction

Daily Quality Loop
- issue: the 2026-08-21 package reached local-ready even though the same accepted species, *Calotriton arnoldi*, had already been completed and published on 2026-06-26
- priority: duplicate-topic gate failure and state correction
- tags: #duplicate-topic-gate #retired-package #rotation-repair
- cause: candidate screening summarized the latest eight rotations but did not complete an exact accepted-scientific-name and package-slug collision search across the full INDEX and package folders before topic lock
- next_action: marked the 2026-08-21 package as a retired duplicate and do-not-post audit artifact, moved its INDEX entry out of Completed, restored the latest completed package and both latest-eight rotations to the 2026-08-20 state, and preserved supplied official evidence without deleting any files
- tomorrow_change: before evidence screening, normalize and search every candidate's accepted scientific name, English and Japanese names, aliases, and proposed slug across Automation memory, every INDEX section, and package folders; reject any completed collision before rotation ranking

## 2026-08-21 — Amboli Lateritic Toad local-ready completion

Daily Quality Loop
- issue: the previous run exposed a full-history duplicate-gate failure, while the selected Amboli species also had a stale 2011 CR record still visible beside its current assessment
- priority: duplicate prevention and status-version control
- tags: #duplicate-topic-gate #status-version-drift #official-evidence-direct #first-pass-visual #local-ready
- cause: the retired run had relied on rotation screening without a complete alias collision pass; secondary Amboli pages had not followed the latest official reassessment link
- next_action: searched accepted name, historical combinations, English aliases, Japanese rendering, and slug across memory, all INDEX sections, package contents, and folders before lock; then followed the current official assessment to Global EN assessed 16 September 2020 and completed first-pass bilingual posters with full QA
- tomorrow_change: retain the full collision search before evidence screening, and when an official page warns that an assessment is not latest, follow the displayed latest-scope link before Copy Lock

## 2026-08-22 — Amboli Lateritic Toad GitHub closeout

Daily Quality Loop
- issue: the completed Amboli package remained local-ready after visual and evidence QA
- priority: publication closeout
- tags: #github-closeout #remote-verification #retired-package-boundary
- cause: GitHub publication was intentionally separated from the Quality Run and required explicit approval for the package plus retired audit payload
- next_action: committed the Amboli package, retired Montseny audit package, and synchronized workflow records as `16699d7`, pushed that commit directly to `origin/master`, verified the remote ref at `16699d7b6142b5a27ec01bf35363b2f42782b935`, and synchronized Amboli README, INDEX, and current state to `completed, published`; Montseny remains `retired, duplicate`
- tomorrow_change: keep future Quality Runs local-ready until an explicitly requested closeout verifies the scoped content commit remotely before changing published-state metadata

## 2026-08-22 — Frigate Island Giant Tenebrionid Beetle local-ready completion

Daily Quality Loop
- issue: the current formal IUCN page is annotated `Needs updating`, while an obsolete 1996 CR label remains discoverable beside the current 2013 VU assessment
- priority: status-version and assessment-year control
- tags: #status-version-drift #assessment-year-drift #species-identity #first-pass-visual #local-ready
- cause: older conservation labels persist online after the present assessment and can be mistaken for current status; the current assessment's 2014 publication year can also be confused with its 2013 assessment year
- next_action: directly inspected the official current record, locked Global VU under D2 assessed 16 November 2013, excluded the superseded CR label, and completed first-pass bilingual six-legged beetle posters with direct-source, X-format, package, pixel-identity, sidecar, full-size, phone-size, and whitespace QA
- tomorrow_change: when an official page is marked `Needs updating`, verify that it is still the current formal assessment, separate assessment from publication year, and inspect previous assessments before Copy Lock

## 2026-08-22 — Frigate Island Giant Tenebrionid Beetle GitHub closeout

Daily Quality Loop
- issue: the completed beetle package remained local-ready after evidence confirmation and final QA
- priority: publication closeout
- tags: #github-closeout #remote-verification #published-state-sync
- cause: GitHub publication was intentionally separated from the Quality Run until the user gave the end-of-day closeout instruction
- next_action: committed the scoped package and synchronized workflow records as `93e64b9`, pushed directly to `origin/master`, verified the remote ref at `93e64b95eeaca812613b6e75c9815fd437226e22`, and synchronized README, INDEX, and current state to `completed, published`
- tomorrow_change: keep future Quality Runs local-ready until an explicit closeout verifies the scoped content commit remotely before changing published-state metadata

## 2026-08-23 — Tenkile local-ready completion

Daily Quality Loop
- issue: the first Japanese source duplicated Card 1's label beneath the scientific name, while the one allowed generative correction removed the text but redrew essentially the full canvas
- priority: exact integrated typography with selected-canvas preservation
- tags: #image-text-error #global-redraw #localized-text-repair #species-identity #local-ready
- cause: Image Gen repeated a locked observation in the header despite the blank-header constraint, and whole-canvas generative editing did not preserve the accepted pixels outside the requested text band
- next_action: rejected and preserved the 99.895%-outside-region redraw, composited only the clean replacement band onto the accepted first source, verified 47,029 changed pixels (2.99%) and 0 changes outside the repair box, then completed the first-pass English companion and full bilingual QA
- tomorrow_change: keep each observation confined to its numbered card in the initial prompt; when a source-gate-passing poster has one localized text defect and a generative edit redraws globally, preserve the accepted source and use a measured pixel-scoped repair only for the defective text area

## 2026-08-23 — Tenkile GitHub closeout

Daily Quality Loop
- issue: the completed Tenkile package remained local-ready after official evidence confirmation and final QA
- priority: publication closeout
- tags: #github-closeout #remote-verification #published-state-sync
- cause: GitHub publication was intentionally separated from the Quality Run until the user gave the end-of-day closeout instruction
- next_action: committed the scoped package and synchronized workflow records as `84cc674`, pushed directly to `origin/master`, verified the remote ref at `84cc67440e8930876a7a49a98c9a010cea31862a`, and synchronized README, INDEX, and current state to `completed, published`
- tomorrow_change: keep future Quality Runs local-ready until an explicit closeout verifies the scoped content commit remotely before changing published-state metadata

## 2026-08-24 — Noble Polypore local-ready completion

Daily Quality Loop
- issue: the direct IUCN assessment page shell loaded but its assessment body did not render during Evidence Lock
- priority: evidence-access caveat contained
- tags: #IUCN-unavailable #official-evidence-fallback #first-pass-visual #local-ready
- cause: the current IUCN delivery layer exposed the route but not the field-level assessment content in either normal retrieval or the in-app browser
- next_action: confirmed the exact Global CR criteria and 22 April 2015 assessment date through the Global Fungal Red List reproduction of IUCN content, disclosed the bounded fallback in both source replies, and completed first-pass bilingual posters plus full QA
- tomorrow_change: attempt the direct IUCN body once, then use one field-level specialist-group reproduction with an explicit access caveat when the official shell remains empty

## 2026-08-25 — Noble Polypore GitHub closeout

Daily Quality Loop
- issue: the completed Noble Polypore package remained local-ready after official evidence confirmation and final QA
- priority: publication closeout
- tags: #github-closeout #remote-verification #published-state-sync
- cause: GitHub publication was intentionally separated from the Quality Run until the user gave the end-of-day closeout instruction
- next_action: committed the scoped package and synchronized workflow records as `3294a91`, pushed directly to `origin/master`, verified the remote ref at `3294a9148d80e1eea27ddec1440a7aebd0cd74be`, and synchronized README, INDEX, and current state to `completed, published`
- tomorrow_change: keep future Quality Runs local-ready until an explicit closeout verifies the scoped content commit remotely before changing published-state metadata

## 2026-08-25 — Tahina Palm local-ready completion

Daily Quality Loop
- issue: bundling all nine official IUCN reference photographs in one browser asset request took far longer than the evidence and visual checks themselves
- priority: ops-friction
- tags: #workflow-friction #official-visual-reference #local-ready
- cause: the visual-reference inventory was narrowed only after downloading every observed species image instead of selecting a morphology-covering subset first
- next_action: reused three authoritative references from the completed bundle, produced first-pass bilingual posters, and finished all direct-source, X-format, package, pixel-identity, phone/full-size, sidecar, and visual QA without repeating the download
- tomorrow_change: inspect the asset inventory first and bundle only three images that cover adult habit, diagnostic structure, and habitat

## 2026-08-26 — Tahina Palm GitHub closeout

Daily Quality Loop
- issue: the completed Tahina Palm package remained local-ready after direct official evidence confirmation and final QA
- priority: publication closeout
- tags: #github-closeout #remote-verification #published-state-sync
- cause: GitHub publication was intentionally separated from the Quality Run until the user gave the end-of-day closeout instruction
- next_action: committed the scoped package and synchronized workflow records as `2834034`, pushed directly to `origin/master`, verified the remote ref at `283403465c77a5d59fa647c0e642394e85e186e3`, and synchronized README, INDEX, and current state to `completed, published`
- tomorrow_change: keep future Quality Runs local-ready until an explicit closeout verifies the scoped content commit remotely before changing published-state metadata

## 2026-08-26 — Desertas Wolf Spider local-ready completion

Daily Quality Loop
- issue: the first Japanese source placed all three locked observation labels beneath the scientific name while leaving the three illustrated cards without copy
- priority: integrated typography and card coherence
- tags: #image-text-error #fresh-canvas-retry #eight-leg-topology #local-ready
- cause: the first composition treated the labels as a header summary despite the per-card text requirement
- next_action: rejected and preserved the first source without using it as an edit target or reference, then used the one allowed fresh-canvas retry to place each exact label in its own card; the first English companion and all direct-source, X-format, package, pixel-identity, phone/full-size, sidecar, anatomy, and whitespace QA passed
- tomorrow_change: in the initial prompt, state each card number, exact label, and forbidden header-summary placement together in one compact placement block before the broader style instructions

## 2026-08-27 — Desertas Wolf Spider GitHub closeout

Daily Quality Loop
- issue: the completed Desertas Wolf Spider package remained local-ready and retained a rejected first Japanese source after final QA
- priority: recoverable cleanup and publication closeout
- tags: #recycle-bin-cleanup #github-closeout #remote-verification #published-state-sync
- cause: GitHub publication and rejected-artifact cleanup were intentionally deferred until the user's end-of-day instruction
- next_action: moved only the rejected first Japanese source to the Recycle Bin, removed its README link, committed the scoped package and synchronized workflow records as `71511b4`, pushed directly to `origin/master`, verified the remote ref at `71511b45bd7a465f4c289ee7d6c96d94509e528d`, and synchronized README, INDEX, and current state to `completed, published`
- tomorrow_change: keep future Quality Runs local-ready until an explicit closeout verifies the package commit remotely before changing published-state metadata, and remove rejected generated images only when the user requests cleanup

## 2026-08-27 — Roatán Spiny-tailed Iguana local-ready completion

Daily Quality Loop
- issue: the canonical English-name hashtag derivation drops the accented `á` in Roatán instead of transliterating it to `a`
- priority: deterministic X-format compatibility
- tags: #x-hashtag-diacritic #first-pass-visual #species-identity #local-ready
- cause: the validator removes non-ASCII punctuation and letters when deriving the required English-name hashtag
- next_action: used the validator-compatible `#RoatnSpinytailedIguana` in both main posts, then completed first-pass bilingual posters and full QA
- tomorrow_change: precompute the validator-derived hashtag before drafting X copy whenever the English common name contains a diacritic

## 2026-08-28 — Roatán Spiny-tailed Iguana GitHub closeout

Daily Quality Loop
- issue: the completed Roatán Spiny-tailed Iguana package remained local-ready after final QA
- priority: scoped publication closeout
- tags: #github-closeout #remote-verification #published-state-sync
- cause: GitHub publication was intentionally deferred until the user's end-of-day instruction
- next_action: committed the scoped package and synchronized workflow records as `a4ec362`, pushed directly to `origin/master`, verified the remote ref at `a4ec362d0e46b7e2f860442408c5695d28c6e127`, and synchronized README, INDEX, and current state to `completed, published`
- tomorrow_change: keep future Quality Runs local-ready until an explicit closeout verifies the package commit remotely before changing published-state metadata

## 2026-08-28 — Cebu Flowerpecker local-ready completion

Daily Quality Loop
- issue: the first Japanese source inserted one unwanted space before the footer colon
- priority: localized integrated typography
- tags: #image-text-error #targeted-edit #species-identity #local-ready
- cause: generated footer typography relaxed the exact ASCII-spacing instruction while the rest of the locked text and composition remained correct
- next_action: kept the source because its full canvas, species identity, and composition passed; used the one allowed targeted text-only repair, reran the direct gate, then completed the first-pass English companion and all QA
- tomorrow_change: place the footer's exact ASCII-spacing rule immediately beside its verbatim text and mark it as a no-reflow hard constraint in the initial prompt

## 2026-08-28 — Cebu Flowerpecker GitHub closeout

Daily Quality Loop
- issue: the completed Cebu Flowerpecker package remained local-ready and retained one rejected Japanese footer-spacing source after final QA
- priority: recoverable cleanup and publication closeout
- tags: #recycle-bin-cleanup #github-closeout #remote-verification #published-state-sync
- cause: GitHub publication and rejected-artifact cleanup were intentionally deferred until the user's end-of-day instruction
- next_action: moved only the rejected Japanese source to the Windows Recycle Bin, removed its README link, committed the scoped package and synchronized workflow records as `bc1903e`, pushed directly to `origin/master`, verified the remote ref at `bc1903ebcd9d724ef2118545bcf052118eaf8159`, and synchronized README, INDEX, and current state to `completed, published`
- tomorrow_change: keep future Quality Runs local-ready until an explicit closeout verifies the package content commit remotely before changing published-state metadata, and remove rejected generated images only when the user requests cleanup

## 2026-08-29 — Asprete local-ready completion

Daily Quality Loop
- issue: the first Japanese source added an unlisted phonetic title line, and the nominally targeted removal redrew 99.935% of the canvas
- priority: selected-canvas preservation with exact integrated typography
- tags: #image-text-error #global-redraw #localized-text-repair #species-identity #local-ready
- cause: the prompt's spelling-assist instruction conflicted with the no-extra-text rule, then whole-canvas generative editing did not preserve accepted pixels outside the tiny title defect
- next_action: rejected the global redraw, composited only the clean title band onto the accepted first source, verified 3,904 changed pixels (0.248%) and zero outside the repair box, then completed the first-pass English companion and full QA
- tomorrow_change: never put spelling-assist text in the visible prompt; if a localized generative edit redraws globally, preserve the accepted canvas and use a measured pixel-scoped repair only for the defective text region

## 2026-08-29 — Asprete GitHub closeout

Daily Quality Loop
- issue: the completed Asprete package remained local-ready after final QA, and two rejected Japanese artifacts remained until the user's cleanup request
- priority: recoverable cleanup and publication closeout
- tags: #recycle-bin-cleanup #github-closeout #remote-verification #published-state-sync
- cause: rejected-artifact cleanup and GitHub publication were intentionally deferred until the user's explicit end-of-day instructions
- next_action: moved only the two rejected Japanese artifacts to the Windows Recycle Bin, reran direct-source, X-format, package, dimension, and pixel-identity checks, committed the scoped package and local-ready workflow records as `45cc343`, pushed directly to `origin/master`, verified the remote ref at `45cc343ce90487ff1725c5a127dbeecb590727ab`, and synchronized README, INDEX, and current state to `completed, published`
- tomorrow_change: keep future Quality Runs local-ready until an explicit closeout verifies the package content commit remotely before changing published-state metadata, and remove rejected generated images only when the user requests cleanup

## 2026-08-30 — Lake Oku Clawed Frog Rescue Run

Daily Quality Loop
- issue: the initial exact-2:3 Japanese poster made the far forelimb read as long facial appendages, and the one fresh-canvas retry again omitted an unambiguous far shoulder-to-four-finger path
- priority: incomplete-publish-blocker
- tags: #species-identity-drift #limb-topology #fresh-canvas-retry #rescue-run
- cause: a broad pear-shaped aquatic frog viewed in three-quarter profile repeatedly hid the far short forelimb against the head or torso even when both EAZA adult and tadpole references and explicit shoulder-path constraints were supplied
- next_action: preserved both exact-2:3/full-canvas rejected Japanese sources, stopped before English production and normalization, and marked the package `incomplete, Rescue Run`
- tomorrow_change: resume the same package only after securing a deliberately different authoritative adult reference or topology route that separates both shoulder origins, both forelimb paths, and both four-finger endpoints; do not use either rejected source as an edit target or reference

## 2026-08-30 — Lake Oku Clawed Frog user-directed recovery and local-ready completion

Daily Quality Loop
- issue: checklist-driven full-limb visibility produced unnatural specimen poses, while repeated surface-defect wording and fine-grained reference texture kept yielding raised-looking skin
- priority: natural pose, smooth aquatic skin, and user-visible quality
- tags: #natural-occlusion #visual-anchor #smooth-skin #recycle-bin-cleanup #local-ready
- cause: the earlier prompt treated visibility of every shoulder, hip, foot, digit, and claw as more important than a believable water-supported pose, then repeated the unwanted surface concept often enough to keep it visually salient
- next_action: moved the five old package/generated images to the Windows Recycle Bin, created a text-free anchor with the far limbs naturally overlapped and broad calm skin colour fields, used only that accepted anchor for a fresh Japanese poster, then used the anchor and accepted Japanese poster for a fresh English companion; completed direct-source, X-format, package, pixel-identity, phone/full-size, natural-occlusion, card, and composition QA
- tomorrow_change: for anatomy-sensitive swimming species, let natural occlusion outrank complete limb display; establish a text-free identity anchor first, describe the desired surface only in positive broad-field terms, and do not advance to the companion language until the first poster passes visual acceptance

## 2026-08-31 — Oceanic Hawaiian Damselfly local-ready completion

Daily Quality Loop
- issue: bundling one official adult reference through the browser asset exporter took more than eight minutes even after the exact asset was selected
- priority: ops-friction
- tags: #workflow-friction #official-visual-reference #first-pass-visual #local-ready
- cause: the page-asset export path stalled after inventory narrowing, while the evidence and both direct poster generations completed normally
- next_action: reused the completed official bundle once, produced first-pass Japanese and English posters, and passed direct-source, X-format, package, pixel-identity, phone/full-size, four-wing/six-leg adult, three-gill naiad, card, and composition QA
- tomorrow_change: when one exact official image URL and species identity are already verified, prefer the first successful local reference copy and do not repeat browser asset bundling during the run

## 2026-08-31 — Lake Oku Clawed Frog and Oceanic Hawaiian Damselfly GitHub closeout

Daily Quality Loop
- issue: both completed packages remained local-ready after final evidence, copy, image, and package QA
- priority: publication closeout
- tags: #github-closeout #remote-verification #published-state-sync
- cause: GitHub publication remained intentionally separate until the user's explicit end-of-day instruction
- next_action: reran direct-source, X-format, package, dimension, pixel-identity, rejected-file-name, and whitespace checks; committed both scoped packages and local-ready workflow records as `5cd4621`, pushed directly to `origin/master`, verified the remote ref at `5cd46219376fe0d3d8c19fdf89ade14bbb7a3c22`, and synchronized both READMEs, INDEX, and current state to `completed, published`
- tomorrow_change: keep future Quality Runs local-ready until an explicit closeout verifies the scoped content commit remotely before changing published-state metadata

## 2026-09-01 — Nimba Otter-shrew local-ready completion

Daily Quality Loop
- issue: earlier candidate screens treated the small dark body as too likely to drift into a generic shrew, rodent, or true-otter silhouette
- priority: species-specific identity without forced anatomy display
- tags: #species-identity #false-silhouette #natural-occlusion #first-pass-visual #local-ready
- cause: the discovery hook was strong, but prose alone did not make the unwebbed feet and thin non-paddle tail visually safer than the better-known aquatic-mammal alternatives
- next_action: paired one verified adult field photograph with explicit compact-body, broad-whiskered-muzzle, unwebbed-foot, thin-tail, and false-silhouette constraints in the initial prompts; both language posters passed first generation, direct-source, X-format, package, pixel-identity, phone/full-size, card, composition, and species-identity QA
- tomorrow_change: when revisiting a previously rejected high-lookalike candidate, require one verified adult identity reference and name both the false familiar silhouette and the adaptations the species specifically lacks before the first generation

## 2026-09-01 — Nimba Otter-shrew GitHub closeout

Daily Quality Loop
- issue: the completed Nimba Otter-shrew package remained local-ready after direct official IUCN evidence confirmation and final QA
- priority: publication closeout
- tags: #github-closeout #remote-verification #published-state-sync
- cause: GitHub publication remained intentionally separate until the user's explicit end-of-day approval
- next_action: reran direct-source, bilingual X-format, package, and whitespace checks; committed the scoped package and local-ready workflow records as `327561a`, pushed directly to `origin/master`, verified the remote ref at `327561a4e321a09b6128165ea22ebe505c9d42fa`, and synchronized README, INDEX, and current state to `completed, published`
- tomorrow_change: keep future Quality Runs local-ready until an explicit closeout verifies the scoped content commit remotely before changing published-state metadata

## 2026-09-02 — Fischer's Egg local-ready completion

Daily Quality Loop
- issue: the selected fungus strongly resembles a familiar food egg, puffball, truffle, or stinkhorn unless its brown outer layer and dry internal spore mass are shown together
- priority: species-specific identity for an object-like fungus
- tags: #species-identity #false-silhouette #official-visual-reference #first-pass-visual #local-ready
- cause: the broad white ovoid silhouette is visually generic by itself even though the species' emergence sequence and cross-section are diagnostic
- next_action: paired two official IUCN specimen views with explicit false silhouettes, kept one intact natural forest-floor hero, and placed the emergence sequence and dry-spore cutaway in separate illustrated cards; both language posters passed first generation and all direct-source, X-format, package, pixel-identity, phone/full-size, card, composition, and species-identity QA
- tomorrow_change: for object-like fungi, lock both the intact exterior and one diagnostic interior view before the first prompt, then keep the hero natural and move the cutaway into a card

## 2026-09-02 — Fischer's Egg Japanese Card 1 typo correction

Daily Quality Loop
- issue: user review caught `タスマシア` in Japanese Card 1 even though Copy Lock correctly specified `タスマニア`
- priority: exact integrated Japanese text without sacrificing accepted species art
- tags: #image-text-error #targeted-edit-global-redraw #measured-local-repair #local-ready
- cause: visual QA treated the similar `シ` and `ニ` silhouettes as correct at poster scale, while the mechanical validators do not OCR integrated image text
- next_action: rejected the nominally targeted edit after it changed 99.83362% of the canvas, then replaced only the erroneous character cell; 659 pixels (0.04190%) changed inside `(194,337)-(221,364)` and zero outside, after which direct-source, X-format, package, pixel-identity, full-size, and phone-size QA were rerun
- tomorrow_change: inspect every unfamiliar place name character by character at a magnified crop before closing Japanese Copy Lock QA

## 2026-09-02 — Fischer's Egg GitHub closeout

Daily Quality Loop
- issue: the completed Fischer's Egg package remained local-ready after the Card 1 correction and full QA
- priority: publication closeout
- tags: #github-closeout #remote-verification #published-state-sync
- cause: GitHub publication remained intentionally separate until the user's explicit end-of-day approval
- next_action: reran direct-source, bilingual X-format, package, dimension, pixel-identity, rejected-file-name, and whitespace checks; committed the scoped package and local-ready workflow records as `510f058`, pushed directly to `origin/master`, verified the remote ref at `510f058953ef6c4865dd80bb30e77738cc652ca5`, and synchronized README, INDEX, and current state to `completed, published`
- tomorrow_change: keep future Quality Runs local-ready until an explicit closeout verifies the scoped content commit remotely before changing published-state metadata

## 2026-09-03 — Café marron local-ready completion

Daily Quality Loop
- issue: exporting four already-visible official IUCN identity images through the browser asset bundler took about 65 minutes, far longer than evidence locking, both poster generations, and final QA combined
- priority: ops-friction
- tags: #workflow-friction #official-visual-reference #first-pass-visual #local-ready
- cause: the selected export set included four related views even though two adult views plus one juvenile view would have established the same identity and stage contrast
- next_action: retained the first successful local bundle, reused it for both first-pass posters, and completed direct-source, X-format, package, pixel-identity, phone/full-size, false-silhouette, card, and composition QA without repeating the export
- tomorrow_change: export the smallest non-redundant official identity set, normally two or three images, and reuse the first successful local copies for the whole run

Improvement Resolution
- tag: #workflow-friction
- count_since_last_fix: one large 65-minute asset-export time sink, following a materially similar eight-minute official-reference export on 2026-08-31
- threshold: one large ops-friction time sink
- improvement_applied: current-state guidance now limits browser reference export to the smallest non-redundant two- or three-image identity set and requires reuse of the first successful local copies
- files_changed: `automation-2-current-state.md`, Daily Quality Loop, and Automation memory
- validation: both first-pass Café marron posters, direct-source gates, bilingual X format, full package QA, pixel identity, phone/full-size review, and whitespace checks passed
- counter_reset: yes

## 2026-09-03 — Café marron GitHub closeout

Daily Quality Loop
- issue: the completed Café marron package remained local-ready after full QA
- priority: publication closeout
- tags: #github-closeout #remote-verification #published-state-sync
- cause: GitHub publication remained intentionally separate until the user's explicit end-of-day approval
- next_action: reran direct-source, bilingual X-format, package, dimension, pixel-identity, and whitespace checks; committed the scoped package and local-ready workflow records as `cc6775e`, pushed directly to `origin/master`, verified the remote ref at `cc6775ec5daacfb5464a43308cea79a981455e97`, and synchronized README, INDEX, and current state to `completed, published`
- tomorrow_change: keep future Quality Runs local-ready until an explicit closeout verifies the scoped content commit remotely before changing published-state metadata

## 2026-09-04 — Oʻahu Tree Snail local-ready completion

Daily Quality Loop
- issue: bundling three already-visible exact target-species photographs still took about 11.5 minutes, even after applying yesterday's smaller-reference-set rule
- priority: ops-friction
- tags: #workflow-friction #official-visual-reference #first-pass-visual #local-ready
- cause: the long multi-species gallery exposed many lazy-loaded assets and the page-asset bundler remained slow despite a narrow three-file request
- next_action: verified target-species alt text before export, retained the first successful three-photo bundle, reused it for both first-pass posters, and completed direct-source, X-format, package, pixel-identity, phone/full-size, false-silhouette, card, typography, and composition QA without another export
- tomorrow_change: on long gallery pages, verify and bundle only exact target-species asset IDs once; do not reopen or rebundle after the first successful local copy

## 2026-09-04 — Oʻahu Tree Snail GitHub closeout

Daily Quality Loop
- issue: the completed Oʻahu Tree Snail package remained local-ready after full QA
- priority: publication closeout
- tags: #github-closeout #remote-verification #published-state-sync
- cause: GitHub publication remained intentionally separate until the user's explicit end-of-day approval
- next_action: reran direct-source, bilingual X-format, package, and whitespace checks; committed the scoped package and local-ready workflow records as `958305d`, pushed directly to `origin/master`, verified the remote ref at `958305db5a7ac30d4ddbe5601dad841a61f90e88`, and synchronized README, INDEX, and current state to `completed, published`
- tomorrow_change: keep future Quality Runs local-ready until an explicit closeout verifies the scoped content commit remotely before changing published-state metadata

## 2026-09-05 — Union Island Gecko Rescue Run

Daily Quality Loop
- issue: the first Japanese poster collapsed three dorsolateral ocellus pairs into a central-looking row and gave the Card 3 gecko extra limbs; the fresh retry fixed both but erased the adult male's mottled head pattern; a user-authorized third generation restored the head and limbs but again collapsed the paired ocelli on the hero and Cards 2/3
- priority: species-specific visual identity across hero and card miniatures
- tags: #species-identity-drift #paired-pattern #limb-anatomy #user-correction #rescue-run
- cause: the first prompt named three pairs without forcing a visible left/right row and centerline gap; the stronger retry over-prioritized body symmetry and simplified the equally important head-scale mosaic
- next_action: deleted both copies of the first rejected generation at the user's request, preserved the second and third under explicit rejected filenames, stopped before English generation, and kept the package needs review because the normal retry plus the user-authorized third-generation exception are exhausted
- tomorrow_change: when a species has several diagnostic pattern zones, lock head pattern, bilateral body pattern, and limb topology as co-equal invariants in the first prompt; do not let one correction flatten another zone

## 2026-09-05 — Union Island Gecko local-ready completion

Daily Quality Loop
- issue: three fresh Japanese generations alternated between losing the bilateral six-ocellus layout, adding limbs, and flattening the mottled head; a nominal head-only generative edit then redrew 99.96599% of the poster
- priority: preserve a user-preferred composition while solving several linked identity zones without compositing
- tags: #species-identity-drift #composition-model #fresh-regeneration #global-redraw-rejection #local-ready
- cause: text-only prompting made the model trade one diagnostic zone against another, while generative editing could not keep the accepted canvas locally bounded
- next_action: used the user's preferred second poster only as a composition/model reference and two real-individual photographs as identity references for an explicitly authorized fresh generation 4; it co-locked the mottled head, paired six-ocellus arrangement, four-limb anatomy, exact Japanese text, and three cards, and the first English companion carried those locks successfully
- tomorrow_change: when several visual identity zones interact, give Image Gen one successful composition model plus separate real identity references on a fresh canvas; reserve bounded repair for deterministic workflows only

Improvement Resolution
- tag: #species-identity-drift
- count_since_last_fix: three material visual catches plus one rejected global-redraw edit in the same package
- threshold: repeated material identity drift across two or more generations
- improvement_applied: split image roles into composition/model reference versus real-individual identity references and regenerated on a fresh canvas with head mosaic, paired ocelli, and limb topology as co-equal locks
- files_changed: Japanese prompt, Sources QA, package README, INDEX, current state, Daily Quality Loop, and Automation memory
- validation: both direct-source gates, bilingual X format, full package QA, direct/posting pixel identity, full-size and `360x540` phone-size review, exact text, species identity, limb/tail anatomy, card, composition, and whitespace checks passed
- counter_reset: yes

## 2026-09-05 — Union Island Gecko visual research reset

Daily Quality Loop
- issue: user review correctly rejected the latest posters because the animal still lacked the species' real structured head pattern; the preceding `completed, local-ready` entry is superseded
- priority: exact-taxon visual identity before generation
- tags: #species-identity-drift #visual-research #head-pattern #user-correction #research-reset
- cause: the prompt and review treated generic brown-olive-charcoal mottling as the head diagnostic, instead of separating the original description's nostril-to-eye olive-green lines, converging postocular nape bands, and single occipital ocellus from the three paired body ocelli
- next_action: moved all nine generated poster PNGs to the Recycle Bin, kept the two real-individual evidence photographs, compared several exact-name/provenance-confirmed web images, rejected unrelated search results, and reopened the package at `needs review, Research Reset`
- tomorrow_change: for a species with a distinctive pattern system, read the live-color description and compare several exact-taxon photographs before Image Gen; count head markings, occipital markings, and body markings as separate anatomical zones

## 2026-09-05 — Union Island Gecko explicit adoption and local-ready packaging

Daily Quality Loop
- issue: repeated head-placement and Card 2 failures made prior mechanical passes unreliable as visual acceptance
- priority: preserve explicit user selection
- tags: #user-acceptance #species-identity-drift #caption-overlap #local-ready
- cause: speculative instructions changed reference-photo geometry; generative local edits also changed surrounding textures
- next_action: the user explicitly accepted the Japanese Card 2 revision after the external texture change was disclosed; copied it unchanged to canonical direct/posting. Produced the English companion and corrected its caption overlap. Both language PNG pairs are 1024x1536 and byte-identical internally; posting sets, eight sidecars and package checks pass.
- tomorrow_change: keep user acceptance distinct from anatomical certification, preserve selected source bytes, and provide enough caption space before companion generation. Exact pupil fidelity was not independently cleared; do not retroactively claim it was.

## 2026-09-05 — Union Island Gecko GitHub closeout

Daily Quality Loop
- issue: the accepted and cleaned package remained `completed, local-ready` after final QA
- priority: keep local completion, rejected-image cleanup, and GitHub publication as explicit separate gates
- tags: #recycle-bin-cleanup #github-closeout #published
- cause: publication was intentionally deferred until the user's explicit end-of-day GitHub instruction
- next_action: moved five failed generated images to the Windows Recycle Bin, preserved the accepted source and four canonical posting assets, reran direct-source, bilingual X-format, package, dimension, pixel-identity, and whitespace checks, committed the scoped package and workflow records as `0ab5d16`, pushed directly to `origin/master`, verified the remote ref, and synchronized README, INDEX, and current state to `completed, published`
- tomorrow_change: keep future Quality Runs local-ready until an explicit closeout verifies the package content commit remotely, and remove rejected generated images only when the user requests cleanup

## 2026-09-06 — Blue-eyed Ground Dove local-ready completion

Daily Quality Loop
- issue: bundling one exact Cornell adult-male identity image took about 25 minutes
- priority: ops-friction
- tags: #workflow-friction #official-visual-reference #first-pass-visual #local-ready
- cause: the browser asset bundler remained slow even for a single exact 640-pixel image
- next_action: retained the first successful local copy, reused it for both first-pass posters, and completed all visual and mechanical QA without another export
- tomorrow_change: prefer an already exposed direct identity asset or the first successful focused bundle, and never repeat the export once the local reference is usable

## 2026-09-06 — Blue-eyed Ground Dove GitHub closeout

Daily Quality Loop
- issue: the completed package remained `completed, local-ready` after final QA
- priority: preserve the explicit boundary between local completion and GitHub publication
- tags: #github-closeout #published #scoped-commit
- cause: publication was intentionally deferred until the user's explicit end-of-day GitHub instruction
- next_action: reran package and whitespace checks; committed the scoped package as `6a58b05`, pushed it to `origin/master`, verified the remote ref, committed README and INDEX published-state metadata as `62d9aa7`, pushed again, and verified remote `master` at `62d9aa7c328d927f114b85ed401b062830282495`
- tomorrow_change: keep future Quality Runs local-ready until an explicit closeout verifies the package content commit remotely before changing published-state metadata

## 2026-09-07 — Acigöl Killifish local-ready completion

Daily Quality Loop
- issue: bundling one exact IUCN SSC identity photograph took about 18 minutes
- priority: ops-friction
- tags: #workflow-friction #official-visual-reference #first-pass-visual #local-ready
- cause: the page-asset bundler remained slow even after the exact target asset had been isolated
- next_action: retained the first successful local copy, reused it for both first-pass posters, and completed direct-source, X-format, package, pixel-identity, phone/full-size, false-silhouette, card, typography, composition, and whitespace QA without another export or any image retry
- tomorrow_change: use an already exposed direct identity asset or the first successful focused bundle, and do not repeat a slow export once the local reference is usable

## 2026-09-07 — Acigöl Killifish GitHub closeout

Daily Quality Loop
- issue: the completed package remained `completed, local-ready` after final QA
- priority: preserve the explicit boundary between local completion and GitHub publication
- tags: #github-closeout #published #scoped-commit
- cause: publication was intentionally deferred until the user's explicit end-of-day GitHub instruction
- next_action: reran direct-source, package, staged-whitespace, and remote-ref checks; corrected four terminal blank-line findings; committed the scoped package and workflow records as `9ea3576`, pushed through the established Git Credential Manager flow, verified remote `master` at `9ea3576358e155284e777b4eeb5fad6a4bed7e21`, and synchronized README, INDEX, and current state to `completed, published`
- tomorrow_change: keep future Quality Runs local-ready until an explicit closeout verifies the scoped package commit remotely before changing published-state metadata

## 2026-09-08 — Sardinian Brook Salamander initial completion claim — superseded

Daily Quality Loop
- superseded: later user review rejected Card 1 anatomy and Card 2 scale; this entry must not be read as current completion state
- issue: bundling four exact-taxon IUCN photographs took about 25 minutes after the target assets had already been isolated
- priority: ops-friction
- tags: #workflow-friction #official-visual-reference #first-pass-visual #local-ready
- cause: the page-asset bundler remained slow, and the initial request included one juvenile variation view in addition to three adult identity roles
- next_action: retained the first successful local bundle, used the three adult views for both languages, kept the juvenile view as variation evidence only, and completed direct-source, X-format, package, pixel, phone/full-size, anatomy, false-silhouette, card, typography, composition, and whitespace QA without a repeat export or image retry
- tomorrow_change: start with at most three role-distinct exact-taxon images; add a fourth only when sex, age, or stage variation materially changes the visual lock

Improvement Resolution
- tag: #workflow-friction
- count_since_last_fix: four consecutive local-ready runs reported slow exact-identity asset bundling
- threshold: the same operational friction recurred in at least three daily runs
- improvement_applied: the production policy now caps the initial exact-taxon bundle at three role-distinct images, with a fourth allowed only for material sex, age, or stage variation
- files_changed: automation-2-production-policy.md, Daily Quality Loop, current state, INDEX, package README, Sources QA, and Automation memory
- validation: both direct-source gates, bilingual X format, full package QA, 1024x1536 dimension checks, phone/full-size visual review, exact text, species identity, anatomy, card, composition, and whitespace checks passed
- counter_reset: yes

## 2026-09-08 — Sardinian Brook Salamander Card 1 correction

- superseded: the subsequent user review rejected this v2 redraw for body topology and egg/larva scale
- User caught a smaller-looking male in Card 1. EAZA 2015 p.5 supports the opposite typical size relationship and a proportionally wider male head.
- Fully regenerated Japanese and English posters with a larger-headed, robust male curving toward the smaller female's trunk. This is a whole-canvas redraw; the original four PNGs are recoverable under superseded-v1.
- Learning: mating-pair QA must verify sexual dimorphism and interaction roles together; a foreshortened reference photograph must not set apparent relative size.
- Canonical images, revision prompts and package records are synchronized; local-ready, unpublished.

## 2026-09-08 — Sardinian Brook Salamander second user rejection

- User rejected v2 body topology and egg/larva scale; recycled eight package PNGs at their request.
- Simplified Card 1 to documented initial jaw grip, synchronized bilingual copy, and redrew the whole composition with separate bodies. Card 2 uses small eggs and a developed gilled larva.
- V3 still suggested a short male and was not adopted. V4 generated for review; earlier completion claims are withdrawn.
- Learning: inspect whole-body continuity and life-stage scale in every miniature before accepting a companion; numeric file checks are not visual acceptance.

## 2026-09-09 — Sardinian Brook Salamander explicit adoption and GitHub closeout

- The user confirmed that the species infographic had been posted to X and instructed that it be treated as completed, closing the remaining v4 visual-review gate.
- Preserved the v4 Japanese and English assets as canonical, retained the rejection/redraw history, and synchronized README, Sources QA, INDEX and current state to `completed, published`.
- Package content commit `0965f09` was pushed to `origin/master` and the remote ref was verified before this published-state metadata update.
- Future rule: when the user explicitly confirms real-world posting and directs completion, record that as final adoption while preserving any known qualitative-illustration caveats.

## 2026-09-09 — Seychelles Sheath-tailed Bat local-ready completion

Daily Quality Loop
- issue: the focused two-image IUCN identity bundle took about 17 minutes despite the post-reset cap and exact asset selection
- priority: ops-friction
- tags: #workflow-friction #official-visual-reference #localized-image-edit #local-ready
- cause: the browser asset bundler remained slow even for two already isolated current-assessment photographs; the Japanese first pass also produced an ambiguous central wing overlap
- next_action: retained the first successful local copies for both languages, made one localized anatomy edit without reopening Copy Lock, and completed direct-source, X-format, package, pixel-identity, full-size, phone-size, false-silhouette, card, typography, composition and whitespace QA
- tomorrow_change: keep exact-taxon bundles minimal and role-distinct, reuse the first successful local copies, and preserve locked copy and card structure when a localized anatomy edit is sufficient

Improvement Resolution
- tag: #workflow-friction
- count_since_last_fix: one recurrence after the 2026-09-08 counter reset
- threshold: not met; no production-policy change this run

## 2026-09-09 — Seychelles Sheath-tailed Bat user rejection and full redraw

- User rejected the earlier Japanese and English posters because the bat anatomy was visibly broken. Review confirmed branching wing, leg and membrane shapes in the hero and the Card 1 miniature; the prior assistant visual acceptance is superseded.
- Moved the four former canonical PNGs to the Windows Recycle Bin, preserving recovery. Evidence images, Copy Lock, posting sets and sidecars were not deleted.
- Fully regenerated Japanese from the two exact-taxon references with one folded-wing hero, exactly two ceiling-gripping feet and no bats inside the cards. One follow-up moved Card 1's heading into its card without changing the accepted anatomy.
- Fully regenerated English from the accepted Japanese replacement and the same references. Both languages now use habitat/prey-only card art and one continuous, naturally occluded hero silhouette.
- Updated ALT text and synchronized the two changed sidecars. Direct-source, X-format, package, pixel-identity, full-size, phone-size, false-silhouette, card, typography, composition and whitespace QA pass; package remains local-ready and unpublished.
- Learning: for bats, a spread-wing or partially open ceiling pose can create false extra membranes even when the prompt counts limbs. If the card claims do not require flight anatomy, default to a folded-wing roost pose and keep secondary card art organism-free.

## 2026-09-09 — Seychelles Sheath-tailed Bat posture review and acceptance

- User questioned whether the species rests with all four limbs and its abdomen against the ceiling. Primary behavioral studies distinguish ordinary rest by the hind limbs only from four-limb ceiling contact during alert behaviour and movement; no inspected source states that the abdomen contacts the ceiling during rest.
- After this evidence distinction was explained, the user accepted the current folded-wing, hind-foot hanging Japanese and English posters.
- Package remains `completed, local-ready`; nothing was posted or published.

## 2026-09-09 — Seychelles Sheath-tailed Bat GitHub closeout

Daily Quality Loop
- issue: the accepted package remained `completed, local-ready` after visual and posture review
- priority: preserve the explicit boundary between local completion and GitHub publication
- tags: #github-closeout #published #scoped-commit
- cause: publication was intentionally deferred until the user's explicit end-of-day GitHub instruction
- next_action: reran direct-source, sidecar, package, pixel-identity and whitespace checks; committed the scoped package and workflow records as `d673a93`, pushed to `origin/master`, and verified remote `refs/heads/master` at `d673a930b8787ea2e9eb9d125bfab0cd87699156` before changing published-state metadata
- tomorrow_change: keep future Quality Runs local-ready until an explicit closeout verifies the content commit remotely before synchronizing published-state metadata

## 2026-09-10 — Canterbury Knobbled Weevil local-ready completion

Daily Quality Loop
- issue: two focused official exact-taxon bundles took about six and a half minutes despite containing only three selected images
- priority: ops-friction
- tags: #workflow-friction #official-visual-reference #first-pass-visual #local-ready
- cause: the browser asset bundler remained slow for both the single DOC image and the two-image IUCN set
- next_action: retained the first successful three role-distinct references, stopped acquisition, and completed both first-pass posters plus all visual and mechanical QA without an image retry
- tomorrow_change: when current official pages already expose exact asset URLs, prefer one focused IUCN bundle and omit a lower-resolution duplicate source

Improvement Resolution
- tag: #workflow-friction
- count_since_last_fix: two recurrences after the 2026-09-08 counter reset
- threshold: not met; no production-policy change this run

## 2026-09-10 — Canterbury Knobbled Weevil GitHub closeout

Daily Quality Loop
- issue: the accepted package remained `completed, local-ready` after the Quality Run
- priority: preserve the explicit boundary between local completion and GitHub publication
- tags: #github-closeout #published #scoped-commit
- cause: publication was intentionally deferred until the user's explicit end-of-day GitHub instruction
- next_action: reran direct-source, sidecar, package, pixel-identity and diff checks; committed the scoped package and workflow records as `e194fa9`, pushed to `origin/master`, and verified remote `refs/heads/master` at `e194fa928f22fe191524a62e45ba7a865511fad1` before changing published-state metadata
- tomorrow_change: keep future Quality Runs local-ready until an explicit closeout verifies the content commit remotely before synchronizing published-state metadata

## 2026-09-11 — Barbie Pagoda local-ready completion

Daily Quality Loop
- issue: one of three selected GFRLI assets was a range-analysis screenshot rather than an identity photograph, while the focused bundle still took about three minutes and twenty-five seconds
- priority: ops-friction
- tags: #workflow-friction #official-visual-reference #asset-screening #local-ready
- cause: the asset name was species-specific but the visible thumbnail had not been checked before bundling
- next_action: retained the first two role-distinct exact-taxon photographs, stopped acquisition, reused them for both languages and completed all visual and mechanical QA without another export
- tomorrow_change: inspect exposed asset names and visible thumbnails before bundling so maps, threat images and logos do not consume the identity-image cap

Improvement Resolution
- tag: #workflow-friction
- count_since_last_fix: three recurrences after the 2026-09-08 counter reset
- threshold: met
- improvement_applied: production policy now requires excluding range maps, threat photographs, logos and other non-identity assets from the capped bundle by checking both asset name and visible thumbnail
- files_changed: automation-2-production-policy.md, Daily Quality Loop, current state, package README, Sources QA, INDEX and Automation memory
- validation: both direct-source gates, bilingual X format, full package QA, 1024x1536 dimension checks, pixel identity, full-size and phone-size visual review, growth-form, false-silhouette, card, typography, composition and whitespace checks passed
- counter_reset: yes

## 2026-09-11 — Barbie Pagoda GitHub closeout

Daily Quality Loop
- issue: the accepted package remained `completed, local-ready` after the Quality Run
- priority: closeout
- tags: #github-closeout #remote-verification #published-state
- cause: publication was intentionally deferred until the user's explicit end-of-day GitHub instruction
- next_action: reran direct-source, sidecar, package and diff checks; committed the scoped package and workflow records as `9829ea5`, pushed to `origin/master`, and verified remote `refs/heads/master` at `9829ea5666422220e35d5e482842389dc982df2d` before changing published-state metadata
- tomorrow_change: keep future Quality Runs local-ready until an explicit closeout verifies the content commit remotely before synchronizing published-state metadata

## 2026-09-12 — Wood's Cycad local-ready completion

Daily Quality Loop
- issue: one correctly screened three-image Kew identity bundle took about eight and a half minutes
- priority: ops-friction
- tags: #workflow-friction #official-visual-reference #localized-image-edit #local-ready
- cause: the browser asset bundler remained slow even after visible thumbnails and filenames had isolated the whole-plant, leaf-crown and pollen-cone roles
- next_action: retained the first successful local copies, reused them for both languages, and applied one localized edit per language to remove a redundant standalone `1916` without reopening Copy Lock or composition
- tomorrow_change: when visible thumbnails already establish the three identity roles, keep one focused bundle, stop after the first usable local copies and avoid a repeat export

Improvement Resolution
- tag: #workflow-friction
- count_since_last_fix: one recurrence after the 2026-09-11 counter reset
- threshold: not met; no production-policy change this run

## 2026-09-12 — Wood's Cycad GitHub closeout

Daily Quality Loop
- issue: the accepted package remained `completed, local-ready` after the Quality Run
- priority: closeout
- tags: #github-closeout #remote-verification #published-state
- cause: publication was intentionally deferred until the user's explicit end-of-day GitHub instruction
- next_action: reran both direct-source gates, sidecar synchronization, full package QA and diff checks; committed the scoped package and workflow records as `2eb9f9f`, pushed to `origin/master`, and verified remote `refs/heads/master` at `2eb9f9f9d7164bdbb112c08c4e56cc2674d74f8b` before changing published-state metadata
- tomorrow_change: keep future Quality Runs local-ready until an explicit closeout verifies the content commit remotely before synchronizing published-state metadata

## 2026-09-13 — Negros Bleeding-heart local-ready completion

Daily Quality Loop
- issue: one correctly screened single-image BirdLife identity bundle took about 14 minutes
- priority: ops-friction
- tags: #workflow-friction #official-visual-reference #first-pass-visual #local-ready
- cause: the browser asset bundler remained slow even after the exact 750x750 species image was isolated by visible thumbnail and filename
- next_action: retained the first successful local copy, used Curio's primary morphology paper to close the remaining identity details, stopped acquisition, and accepted both first-pass posters after full visual and mechanical QA
- tomorrow_change: stop after the first usable exact-taxon photo when a primary paper settles the remaining visual lock

Improvement Resolution
- tag: #workflow-friction
- count_since_last_fix: two recurrences after the 2026-09-11 counter reset
- threshold: not met; no production-policy change this run

## 2026-09-14 — Negros Bleeding-heart GitHub closeout

Daily Quality Loop
- issue: the accepted package remained `completed, local-ready` after the Quality Run
- priority: closeout
- tags: #github-closeout #remote-verification #published-state
- cause: publication was intentionally deferred until the user's explicit end-of-day GitHub instruction
- next_action: reran both direct-source gates, bilingual X-format, full package, dimension and diff checks; committed the scoped package and workflow records as `e8debdd`, pushed to `origin/master`, and verified remote `refs/heads/master` at `e8debdd0939b90f094f1e366ce2e1a0cd2a685ff` before changing published-state metadata
- tomorrow_change: keep future Quality Runs local-ready until an explicit closeout verifies the content commit remotely before synchronizing published-state metadata

## 2026-09-14T20:04:28+09:00 — Nguru Spiny Pygmy Chameleon Quality Run completed

- Completed `2026-09-14-nguru-spiny-pygmy-chameleon` for Nguru Spiny Pygmy Chameleon / ヌグルコノハカメレオン / *Rhampholeon acuminatus*. Full-history accepted-name, subgeneric-combination, documented-misspelling, English-alias, Japanese-rendering and slug searches found no completed or retired collision; earlier occurrences were candidate-only.
- Screened Nguru Spiny Pygmy Chameleon, Central Rock-rat and Kauaʻi Cave Wolf Spider. The selected chameleon ranked first for its visible nose-and-dorsal-points doorway, directly inspectable current IUCN record, complementary morphology/behaviour paper and two exact-taxon references; Reptiles being absent from the previous latest eight was only the final tie-breaker.
- The directly inspected current IUCN record `T172524A1344202` confirms Global CR under B1ab(iii,v), assessed 21 August 2013 and marked Needs updating. ITIS, Redbond et al. 2021, the original description and Tiergarten Schonbrunn support the accepted name, roughly seven-centimetre adult-male scale, larger downward male rostral extension, pointed head/back scales, crepuscular activity and use of leaf litter and low vegetation.
- ヌグルコノハカメレオン is a published specialist rendering, not a claimed standardized national-list name. No population number is used.
- Two visibly screened Tiergarten Schonbrunn photographs lock robust and slender adult proportions, the male rostral process, low dorsal crest, granular green-brown pattern, grasping feet and tapered tail. One targeted Japanese text-only retry removed an invalid extra title line; the first English companion passed without retry.
- Four canonical PNGs are exact `1024x1536` and pixel-identical within language. Eight UTF-8 sidecars and direct-source, X-format, package, full-size/phone-size, anatomy, false-silhouette, typography, card, composition and whitespace QA pass.
- Package, INDEX, current state, Daily Quality Loop and Automation memory are synchronized at `completed, local-ready`. Git, GitHub and X were not mutated. Current run time: 2026-09-14T20:04:28+09:00.

Daily Quality Loop
- issue: one correctly screened two-image Tiergarten Schonbrunn identity bundle took about 25 minutes
- priority: ops-friction
- tags: #workflow-friction #official-visual-reference #localized-image-edit #local-ready
- cause: browser asset bundling remained slow after both visible carousel targets and filenames had isolated the two necessary identity roles
- next_action: retained the first successful local copies for both languages, stopped acquisition, used one bounded Japanese text-only retry and completed all visual and mechanical QA
- tomorrow_change: preserve the existing one-bundle and first-usable-copy cap; record external latency without weakening the identity evidence gate

Improvement Resolution
- tag: #workflow-friction
- count_since_last_fix: three recurrences after the 2026-09-11 counter reset
- threshold: met
- improvement_applied: documented a policy no-op because the current production policy already requires one focused role-distinct bundle, first-usable-copy reuse and immediate stop; another rule would duplicate the existing deterministic bound
- files_changed: Daily Quality Loop, current state, package README, Sources QA, INDEX and Automation memory; production policy unchanged
- validation: both direct-source gates, bilingual X format, full package QA, exact 1024x1536 dimensions, within-language pixel identity, full-size and phone-size visual review, anatomy, false-silhouette, card, typography, composition and whitespace checks passed
- counter_reset: yes

## 2026-09-14T20:14:31+09:00 — Nguru chameleon rejected-image cleanup

Daily Quality Loop
- issue: the completed package retained one rejected Japanese first-attempt audit PNG, while its hash-identical source remained in the Image Gen cache
- priority: cleanup
- tags: #rejected-image-cleanup #selected-poster-preservation #local-ready
- cause: the invalid-title first attempt was intentionally preserved until the user explicitly requested cleanup
- next_action: hash-protected the accepted Japanese and English direct sources, verified both rejected copies as the same SHA-256 `554DECDA2E6C06A312FD6181F1E1E52D14A18C62A81FFA3EB866BAFA48B5FDB5`, and moved exactly those two files to the Windows Recycle Bin
- tomorrow_change: continue retaining failed art only until explicit cleanup, then recycle exact hash-matched targets without touching canonical posters or biological evidence

## 2026-09-14T21:45:46+09:00 — Nguru chameleon GitHub closeout

Daily Quality Loop
- issue: the accepted package remained `completed, local-ready` after production and rejected-image cleanup
- priority: closeout
- tags: #github-closeout #remote-verification #published-state
- cause: publication was intentionally deferred until the user's explicit end-of-day GitHub instruction
- next_action: reran both direct-source gates, sidecar synchronization, full package, dimension, pixel-identity and diff checks; committed the scoped package and workflow records as `c6f3c8f`, pushed to `origin/master`, and verified remote `refs/heads/master` at `c6f3c8fb91f9778592cca8510f8adcfeda1c2297` before changing published-state metadata
- tomorrow_change: keep future Quality Runs local-ready until an explicit closeout verifies the content commit remotely before synchronizing published-state metadata

## 2026-09-15T19:42:12+09:00 — Kauaʻi Cave Wolf Spider local-ready completion

- Completed `2026-09-15-kauai-cave-wolf-spider` for Kauaʻi Cave Wolf Spider / カウアイ洞窟オオカミグモ / *Adelocosa anops*. Full-history accepted-name, English/Hawaiian aliases, Japanese rendering and slug searches found candidate-only mentions and no completed or retired collision; Lord Howe Island Stick Insect was rejected as a completed duplicate.
- Screened Kauaʻi Cave Wolf Spider, Tasmanian Giant Freshwater Crayfish and Lord Howe Island Stick Insect. The selected spider ranked first for its complete eye loss, current official status review and exact-taxon public-domain reference; Other invertebrates being absent from the previous latest eight was only the final tie-breaker.
- The final USFWS 2022 five-year review retains Endangered status under the U.S. Endangered Species Act. The current USFWS profile, World Spider Catalog, ITIS and exact-taxon photograph support accepted identity, complete eye loss, colours, long sensory hairs and parent-back spiderlings. No global IUCN category or population total is used.
- One focused USFWS photo bundle took about eight and a half minutes. The first usable local copy was retained for both languages and acquisition stopped.
- One targeted Japanese Image Gen edit removed false eye dots from Card 3 spiderlings; a deterministic local text-safe repair restored the exact locked footer punctuation. The first English companion passed without retry.
- Four canonical PNGs are exact `1024x1536` and pixel-identical within language. Eight UTF-8 sidecars and direct-source, X-format, package, full-size/phone-size, anatomy, false-silhouette, typography, card, composition and whitespace QA pass.
- Package, INDEX, current state, Daily Quality Loop and Automation memory are synchronized at `completed, local-ready`. Git, GitHub and X were not mutated. Current run time: 2026-09-15T19:42:12+09:00.

Daily Quality Loop
- issue: mixed Japanese-English footer punctuation remained ASCII after the one allowed targeted Image Gen retry
- priority: quality-drift
- tags: #image-text-error #localized-image-edit #local-ready
- cause: Image Gen preserved the first pass's ASCII colon and parentheses while correctly removing the false eye dots requested in the same localized edit
- next_action: applied one deterministic text-safe footer repair, then reran direct-source, phone/full-size, X-format, sidecar, package, pixel-identity and whitespace checks
- tomorrow_change: for mixed Japanese-English legal footers, prefer locking simple ASCII punctuation before art unless fullwidth punctuation is materially required

## 2026-09-15T22:52:38+09:00 — Kauaʻi Cave Wolf Spider official IUCN correction

Daily Quality Loop
- issue: the local-ready package incorrectly said that no global IUCN assessment was confirmed and used U.S. ESA status as the public footer even though an official IUCN assessment exists
- priority: evidence-integrity
- tags: #official-evidence-miss #IUCN #evidence-lock-reopened #localized-image-edit #local-ready
- cause: an unsuccessful name-based web search was treated as evidence absence, and the newer 2022 USFWS national review displaced the older formal global IUCN assessment instead of remaining separate context
- next_action: directly inspected the user-supplied official IUCN PDF and matching page capture; confirmed Global EN under B1+2c ver 2.3, assessed 1 August 1996 as `T513A13058776` and marked `Needs Updating`; reopened Evidence Lock and Copy Lock; synchronized both posters, X sets, sidecars, README, Sources QA, INDEX and state records; retained the 2022 U.S. ESA review only as national context
- tomorrow_change: before any no-IUCN conclusion, require an exact accepted-name search plus direct numeric record, DOI/PDF and supplied-official-artifact checks; a national legal review may corroborate context but never replace an existing global IUCN footer

## 2026-09-15T23:11:56+09:00 — Kauaʻi Cave Wolf Spider GitHub closeout

Daily Quality Loop
- issue: the corrected package remained `completed, local-ready` after final QA
- priority: closeout
- tags: #github-closeout #remote-verification #published-state #IUCN-correction
- cause: publication was intentionally deferred until the user's explicit end-of-day GitHub instruction
- next_action: removed two hash-identical temporary repair-candidate copies, reran package/X/sidecar/diff checks, committed the package and synchronized workflow records as `938e23b`, pushed to `origin/master`, and verified remote `refs/heads/master` at `938e23bccbe000fd8c66c2625904146b049de25e` before changing published-state metadata
- tomorrow_change: keep future Quality Runs `completed, local-ready` until an explicitly requested closeout verifies the content commit remotely before synchronizing published-state metadata

## 2026-09-19T10:28:46+09:00 — Cuban Greater Funnel-eared Bat local-ready completion

Daily Quality Loop
- issue: a nominally targeted removal of one unrequested Japanese prose block redrew `99.92199%` of the canvas
- priority: quality-drift contained
- tags: #image-text-error #localized-image-edit #selected-poster-preservation #local-ready
- cause: the generated edit followed the semantic request but did not preserve accepted pixels outside the requested cave-wall region
- next_action: rejected the global redraw, accepted a bounded local repair changing `141,923` pixels (`9.02322%`) only in `(28,228)-(403,610)`, then reran direct-source, full-size/phone-size, X-format, sidecar, package, pixel-identity and whitespace checks
- tomorrow_change: retain the existing measured local-repair rule; no policy change is needed because the current guard correctly rejected the near-global redraw

## 2026-09-19T11:36:12+09:00 — Cuban Greater Funnel-eared Bat GitHub closeout

Daily Quality Loop
- issue: the verified package remained `completed, local-ready` after final QA
- priority: closeout
- tags: #github-closeout #remote-verification #published-state
- cause: publication was intentionally deferred until the user's explicit end-of-day GitHub instruction
- next_action: reran direct-source, sidecar, X-format, package and whitespace checks; committed the package and INDEX as `b4042d0`; pushed to `origin/master`; and verified remote `refs/heads/master` at `b4042d0be0044c2c86e014038766c90a63e120c7` before changing published-state metadata
- tomorrow_change: keep future Quality Runs `completed, local-ready` until an explicitly requested closeout verifies the content commit remotely before synchronizing published-state metadata

## 2026-09-16T21:44:33+09:00 — Pink Handfish local-ready completion

- Completed `2026-09-16-pink-handfish` for Pink Handfish / ピンクハンドフィッシュ / *Brachiopsilus dianthus*. Full-history accepted-name, English-name, Japanese-rendering and slug searches found no collision; the completed Red Handfish package is a separate taxon and remains excluded from repeat.
- Screened Pink Handfish, Oxleyan Pygmy Perch and Monterrey Platyfish. Pink Handfish ranked first for its 22-year record gap, confirmed deep-camera rediscovery, walking-fin silhouette, authoritative evidence and exact-taxon photograph; Fishes being absent from the latest eight was only the final tie-breaker.
- The formal IUCN DOI and current mirrors initially identified Global EN under B1ab(v)+2ab(v), assessed 30 April 2018 and published in 2020. The later user-supplied official PDF and matching page capture directly confirmed those fields and retired the dynamic-page access caveat.
- One exact-taxon photograph locks smooth pink-red mottling, small eyes, the centered lure, two tall dorsal spines and attached broad pectoral fins. Both first-pass posters were accepted without retry.
- Four canonical PNGs are exact `1024x1536` and pixel-identical within language. Eight UTF-8 sidecars and direct-source, X-format, full-package, full-size/phone-size, anatomy, false-silhouette, typography, card, composition and whitespace QA pass.
- Package, INDEX, current state, Daily Quality Loop and Automation memory are synchronized at `completed, local-ready`. Git, GitHub and X were not mutated. Current run time: 2026-09-16T21:44:33+09:00.

Daily Quality Loop
- issue: the current IUCN 2026-1 species-page shell loaded without dynamic assessment values
- priority: fact-risk contained before Copy Lock
- tags: #IUCN-unavailable #official-evidence-fallback #first-pass-visual #local-ready
- cause: the official client rendered the route and version but not the species fields
- next_action: used the exact formal DOI plus the 2023 Tasmanian government statement and authoritative current mirrors, disclosed the access boundary and retained the 2018 assessment year
- tomorrow_change: keep the existing bounded route of one direct official attempt followed by one disclosed field-level government or specialist fallback

## 2026-09-16T21:56:40+09:00 — Pink Handfish official IUCN evidence confirmed

Daily Quality Loop
- issue: the local-ready package retained a bounded dynamic-page access caveat after the matching official IUCN assessment PDF and species-page capture became available
- priority: evidence-quality
- tags: #IUCN-unavailable #official-evidence-confirmed #local-ready
- cause: the original run could identify the formal DOI and record but could not render the species fields directly
- next_action: inspected all ten PDF pages plus the matching page capture; directly confirmed Global EN under B1ab(v)+2ab(v) ver 3.1, assessed 30 April 2018 and published in 2020; preserved both originals with matching SHA-256 hashes; removed the obsolete access caveat from package and state records; retained all poster and posting copy unchanged because it was already correct
- tomorrow_change: when a matching official PDF and page capture arrive, replace a temporary access caveat with direct evidence and avoid unnecessary regeneration when Copy Lock already matches

## 2026-09-16T22:08:48+09:00 — Pink Handfish GitHub closeout

Daily Quality Loop
- issue: the verified package remained `completed, local-ready` after official-evidence confirmation and final QA
- priority: closeout
- tags: #github-closeout #remote-verification #published-state
- cause: publication was intentionally deferred until the user's explicit end-of-day GitHub instruction
- next_action: reran direct-source, X-format, package, pixel-identity and whitespace checks; committed the package and synchronized workflow records as `2a2c047`; pushed to `origin/master`; and verified remote `refs/heads/master` at `2a2c0471619bbc39f197d941da8c0d7a23b33ab4` before changing published-state metadata
- tomorrow_change: keep future Quality Runs `completed, local-ready` until an explicitly requested closeout verifies the content commit remotely before synchronizing published-state metadata

## 2026-09-17T10:32:22+09:00 — Bullock's Mountains False Toad local-ready completion

Daily Quality Loop
- issue: a nominally targeted removal of one unrequested Japanese callout redrew `99.85778%` of the canvas
- priority: quality-drift contained
- tags: #image-text-error #localized-image-edit #selected-poster-preservation #local-ready
- cause: the generated edit preserved composition semantically but did not preserve accepted pixels outside the requested defect
- next_action: rejected the global redraw, accepted a bounded local repair changing `52,586` pixels (`3.34333%`) only in `(708,159)-(1024,364)`, then reran direct-source, full-size/phone-size, X-format, sidecar, package, pixel-identity and whitespace checks
- tomorrow_change: keep measuring nominally targeted edits and preserve the accepted source whenever a bounded local text-safe repair can close the defect

## 2026-09-17T21:22:18+09:00 — Bullock's Mountains False Toad GitHub closeout

Daily Quality Loop
- issue: the verified package remained `completed, local-ready` after final QA
- priority: closeout
- tags: #github-closeout #remote-verification #published-state
- cause: publication was intentionally deferred until the user's explicit end-of-day GitHub instruction
- next_action: reran direct-source, X-format, package, pixel-identity and whitespace checks; committed the package and restored art-direction policy as `7806b5d`; pushed to `origin/master`; and verified remote `refs/heads/master` at `7806b5d9544bc0d76ef11302dd4aa2ffd10da49e` before changing published-state metadata
- tomorrow_change: keep future Quality Runs `completed, local-ready` until an explicitly requested closeout verifies the content commit remotely before synchronizing published-state metadata

## 2026-09-20T20:10:55+09:00 — Black-faced Spoonbill local-ready completion

Daily Quality Loop
- issue: none; both first-pass posters passed biological identity, anatomy, copy, cards, crayon/oil-pastel style and mobile-readability review
- priority: clean completion
- tags: #first-pass-visual #crayon-oil-pastel #local-ready
- cause: Evidence Lock, stage-specific visual identity constraints and exact cards-v2 Copy Lock were settled before generation
- next_action: synchronized four canonical PNGs, eight sidecars, package records, INDEX and active state, then ran final mechanical and visual checks
- tomorrow_change: no policy change; retain the current Evidence Lock, Copy Lock and style-gate sequence

## 2026-09-24T22:08:36+09:00 — Madagascar Laceleaf GitHub closeout

Daily Quality Loop
- issue: none; the completed local-ready package was ready for the explicitly requested GitHub closeout
- priority: clean publication closeout
- tags: #github #published #remote-verified
- cause: GitHub publication was intentionally deferred until the user's explicit end-of-day instruction
- next_action: reran package and whitespace checks; committed the package and workflow records as `531b837`; pushed to `origin/master`; and verified remote `refs/heads/master` at `531b837dbe91329e1b378cf7e8721b7cb3304b14` before changing published-state metadata
- tomorrow_change: keep future Quality Runs `completed, local-ready` until an explicitly requested closeout verifies the content commit remotely before synchronizing published-state metadata

## 2026-09-20T21:27:32+09:00 — Black-faced Spoonbill GitHub closeout

Daily Quality Loop
- issue: the verified package remained `completed, local-ready` after final QA
- priority: closeout
- tags: #github-closeout #remote-verification #published-state
- cause: GitHub publication was intentionally deferred until the user's explicit end-of-day instruction
- next_action: reran direct-source, package and whitespace checks; committed the package and workflow records as `089761a`; pushed to `origin/master`; and verified remote `refs/heads/master` at `089761adecc0be017b0f4443b0a9b405f7151351` before changing published-state metadata
- tomorrow_change: keep future Quality Runs `completed, local-ready` until an explicitly requested closeout verifies the content commit remotely before synchronizing published-state metadata

## 2026-09-21T22:12:13+09:00 — Queen Alexandra's Birdwing local-ready completion

Daily Quality Loop
- issue: the English title's handwritten apostrophe was initially ambiguous at fit-to-window size and prompted one unnecessary title-only Image Gen edit experiment
- priority: quality-drift contained
- tags: #copy-lock #magnified-review #selected-poster-preservation #crayon-oil-pastel #local-ready
- cause: the curved handwritten glyph was present but visually subtle at the first review scale
- next_action: inspected a magnified title crop, confirmed the original locked title, rejected the needless globally redrawn edit and retained the first-pass English source; all mechanical and visual gates were rerun
- tomorrow_change: magnify any questionable single glyph before requesting a generative text correction; no production-policy change is needed

## 2026-09-21T22:29:53+09:00 — Queen Alexandra's Birdwing GitHub closeout

Daily Quality Loop
- issue: the verified package remained `completed, local-ready` after final QA
- priority: closeout
- tags: #github-closeout #remote-verification #published-state
- cause: GitHub publication was intentionally deferred until the user's explicit end-of-day instruction
- next_action: removed rejected review-only images from the tracked package without deleting them, reran package and whitespace QA, committed the package and workflow records as `6583b17`, pushed to `origin/master`, and verified remote `refs/heads/master` at `6583b17a913fc4c7f7fbd179355e1fc068d43ba3` before changing published-state metadata
- tomorrow_change: keep future Quality Runs `completed, local-ready` until an explicitly requested closeout verifies the content commit remotely before synchronizing published-state metadata

## 2026-09-22T16:38:27+09:00 — Sunflower Sea Star local-ready completion

Daily Quality Loop
- issue: none; both first-pass posters passed biological identity, connected-arm anatomy, exact copy, cards, crayon/oil-pastel style and mobile-readability review
- priority: clean completion
- tags: #first-pass-visual #crayon-oil-pastel #local-ready
- cause: Evidence Lock separated variable arm count from the up-to-24 claim and the prompts required every visible arm to trace back to one broad central disc
- next_action: synchronized four canonical PNGs, eight sidecars, package records, INDEX and active state, then ran final mechanical and visual checks
- tomorrow_change: no policy change; retain the current Evidence Lock, Copy Lock and style-gate sequence

## 2026-09-22T20:12:13+09:00 — Sunflower Sea Star GitHub closeout

Daily Quality Loop
- issue: the verified package remained `completed, local-ready` after final QA
- priority: closeout
- tags: #github-closeout #remote-verification #published-state
- cause: GitHub publication was intentionally deferred until the user's explicit end-of-day instruction
- next_action: reran direct-source, sidecar, package, pixel-identity and whitespace checks; committed the package and workflow records as `28aa81e`; pushed to `origin/master`; and verified remote `refs/heads/master` at `28aa81ee09b5af94e4fa3cf4b6b0a50dc3923aa2` before changing published-state metadata
- tomorrow_change: keep future Quality Runs `completed, local-ready` until an explicitly requested closeout verifies the content commit remotely before synchronizing published-state metadata

## 2026-09-23T20:04:59+09:00 — Geometric Tortoise local-ready completion

Daily Quality Loop
- issue: none; both first-pass posters passed exact-taxon identity, shell-network anatomy, exact copy, cards, crayon/oil-pastel style and mobile-readability review
- priority: clean completion
- tags: #first-pass-visual #crayon-oil-pastel #local-ready
- cause: Evidence Lock fixed the cross-scutal ray network, natural limb occlusion and three evidence-backed discovery cards before generation
- next_action: synchronized four canonical PNGs, eight sidecars, package records, INDEX and active state, then ran final mechanical and visual checks
- tomorrow_change: no policy change; retain the current Evidence Lock, Copy Lock and style-gate sequence

## 2026-09-23T20:42:26+09:00 — Geometric Tortoise GitHub closeout

Daily Quality Loop
- issue: the verified package remained `completed, local-ready` after final QA
- priority: closeout
- tags: #github-closeout #remote-verification #published-state
- cause: GitHub publication was intentionally deferred until the user's explicit end-of-day instruction
- next_action: reran direct-source, sidecar, package and whitespace checks; committed the package and workflow records as `e990668`; pushed to `origin/master`; and verified remote `refs/heads/master` at `e990668b5c11205741ad8275575a6af1d149cece` before changing published-state metadata
- tomorrow_change: keep future Quality Runs `completed, local-ready` until an explicitly requested closeout verifies the content commit remotely before synchronizing published-state metadata

## 2026-09-24T21:23:22+09:00 — Madagascar Laceleaf local-ready completion

Daily Quality Loop
- issue: none; both first-pass posters passed exact growth-form identity, vein-grid anatomy, exact copy, cards, crayon/oil-pastel style and mobile-readability review
- priority: clean completion
- tags: #first-pass-visual #crayon-oil-pastel #plants #local-ready
- cause: Evidence Lock fixed the one-corm rosette, continuous living leaf margin, developmental perforation sequence and three evidence-backed discovery cards before generation
- next_action: synchronized four canonical PNGs, eight sidecars, package records, INDEX and active state, then ran final mechanical and visual checks
- tomorrow_change: no policy change; retain the current Evidence Lock, Copy Lock and style-gate sequence

## 2026-09-25T20:07:33+09:00 — Leafy Seadragon local-ready completion

Daily Quality Loop
- issue: none; both first-pass posters passed exact-taxon identity, fin/flap anatomy, exposed male tail-brooding, exact copy, cards, crayon/oil-pastel style and mobile-readability review
- priority: clean completion
- tags: #first-pass-visual #crayon-oil-pastel #fishes #local-ready
- cause: Evidence Lock fixed the bony ringed body, tubular snout, separate transparent swimming fins, branching skin-flap attachment and exposed male tail-brooding surface before generation
- next_action: synchronized four canonical PNGs, eight sidecars, package records, INDEX and active state, then ran final mechanical and visual checks
- tomorrow_change: no policy change; retain the current Evidence Lock, Copy Lock and style-gate sequence

## 2026-09-25T21:25:09+09:00 — Leafy Seadragon GitHub closeout

Daily Quality Loop
- issue: the verified package remained `completed, local-ready` after final QA
- priority: closeout
- tags: #github-closeout #remote-verification #published-state
- cause: GitHub publication was intentionally deferred until the user's explicit end-of-day instruction
- next_action: reran direct-source, sidecar, package and whitespace checks; committed the package and workflow records as `067765b`; pushed to `origin/master`; and verified remote `refs/heads/master` at `067765b3091d5d826abe1cd2d5683e61923b3d95` before changing published-state metadata
- tomorrow_change: keep future Quality Runs `completed, local-ready` until an explicitly requested closeout verifies the content commit remotely before synchronizing published-state metadata

## 2026-09-26T10:48:28+09:00 — Sunbittern local-ready completion

Daily Quality Loop
- issue: the first pre-image check rejected the prompt text-block syntax and warned that the structured IUCN check line was missing; both were fixed before art
- priority: ops-friction, contained
- tags: #workflow-friction #copy-lock #local-ready
- cause: the first prompt draft used numbered inline-quoted strings instead of the brief's exact quote-per-line parser format, while IUCN evidence appeared only in prose bullets
- next_action: matched the required prompt grammar and added the explicit IUCN record; pre-image QA then passed before generation, and both first-pass posters passed direct-source and full-package QA
- tomorrow_change: build the nine quote-per-line prompt strings and structured IUCN line before the first pre-image validator run

## 2026-09-26T19:08:17+09:00 — Sunbittern GitHub closeout

Daily Quality Loop
- issue: the completed package remained `completed, local-ready` pending the user's end-of-day GitHub request
- priority: closeout
- tags: #github-closeout #remote-verification #published-state
- cause: GitHub publication is separate from local production and X publication
- next_action: committed the package as `3ef59e8`, pushed to `origin/master` and verified the remote branch at `3ef59e817ea795170b6d9bb3aaf315f50ed856df` before updating package, INDEX and current-state metadata to `completed, published`
- tomorrow_change: keep new Quality Runs `completed, local-ready` until an explicitly requested closeout verifies the remote commit before synchronizing published-state metadata

## 2026-09-27T18:51:20+09:00 — Axolotl Quality Run completed

Daily Quality Loop
- issue: the first Japanese regeneration card showed detached limb pieces; the single targeted retry corrected the illustration but redrew fine pixels across the whole canvas
- priority: quality-drift, contained
- tags: #species-identity-drift #localized-image-edit #local-ready
- cause: the generative editor followed the semantic request while not preserving accepted pixels outside the card
- next_action: reviewed the entire selected image, every defining feature and all locked text after the retry; both language packages passed visual and mechanical QA
- tomorrow_change: when a requested local image edit returns, compare the whole canvas before acceptance and record whether it remained local

## 2026-09-27T21:41:30+09:00 — Axolotl GitHub closeout

- Revalidated the Axolotl and Sunbittern packages, synchronized posting sidecars, and checked whitespace before publication.
- Published the Axolotl package and INDEX in content commit `951b55b`; remote `refs/heads/master` was verified at `951b55b05b107a2f6764f5853c7b46cf4a90af16` before the published-state update.
- The metadata update includes the restored Japanese series hashtag for Sunbittern and Axolotl, its synchronized caption sidecar, and the required Japanese hashtag template wording. Nothing was posted to X.

## 2026-09-28T20:19:34+09:00 — Okapi local-ready completion

Daily Quality Loop
- issue: none; both first-pass posters passed species identity, exact copy, illustrated-card, crayon/oil-pastel and phone-size gates
- priority: clean completion
- tags: #first-pass-visual #crayon-oil-pastel #local-ready
- cause: Evidence Lock fixed female anatomy, rump-limited stripes, connected browsing tongue and natural leg occlusion before generation
- next_action: synchronized four canonical PNGs, eight sidecars, package records, INDEX and current state; full package QA passed
- tomorrow_change: no policy change; retain the current evidence, copy and visual-gate sequence

## 2026-09-28T21:54:02+09:00 — Okapi GitHub closeout

- Revalidated both direct posters, synchronized sidecars, full package QA and whitespace before publication.
- Published the Okapi package and INDEX in content commit `a21c84d`; remote `refs/heads/master` was verified at `a21c84dee948b82009fd95c4a2bcb7baa3463074` before changing the published-state metadata.
- Updated README, INDEX and current state to `completed, published`. Nothing was posted to X.

## 2026-09-29T21:21:42+09:00 — Secretarybird local-ready completion

Daily Quality Loop
- issue: the IUCN dynamic page returned 403, but exact-record citation and institutional assessment-date mirrors agreed on Global EN assessed 30 April 2020
- priority: ops-friction, contained
- tags: #IUCN-unavailable #local-ready
- cause: direct dynamic page access was restricted in this environment
- next_action: documented the exact DOI, SANBI, BirdLife South Africa and AfDB fallback; completed both first-pass posters and full package QA
- tomorrow_change: no policy change; continue exact-record corroboration when a dynamic assessment page is unavailable

## 2026-09-29T22:26:36+09:00 — Secretarybird official evidence confirmed

- User-supplied official IUCN PDF and current-page capture directly confirm Global EN, record `T22696221A173647556`, assessed 30 April 2020; the PDF separately labels publication year 2020.
- SHA-256 matching copies are retained in the package references; the initial indirect-evidence caveat is retired in package provenance, INDEX and current state.
- Public posters, Copy Locks, X posting sets and sidecars were already correct and remain unchanged. GitHub and X publication remain separate.

## 2026-09-29T22:57:09+09:00 — Secretarybird GitHub closeout

- Revalidated synchronized sidecars, full package QA and whitespace before publication.
- Published the Secretarybird package and INDEX in content commit `95eaf9f`; remote `refs/heads/master` was verified at `95eaf9f9912fe5c2ec81ea45214329a1905c8695` before changing published-state metadata.
- Updated README, INDEX and current state to `completed, published`. Nothing was posted to X.

## 2026-09-30T22:18:32+09:00 — Giant Anteater local-ready completion

Daily Quality Loop
- issue: English card 1 heading said “Walking on curled claws”, implying weight on the claws rather than the outer forefoot
- priority: copy-precision, contained
- tags: #copy-lock #anatomy-wording #local-ready
- cause: the heading was shorter than its accurate explanation but changed the implied contact surface
- next_action: one targeted English edit changed “on” to “with”; the entire poster was rechecked, both direct sources and full package QA passed
- tomorrow_change: check locomotion and mechanism prepositions in card headings against the explanatory sentence before art

## 2026-10-01T08:42:04+09:00 — Giant Anteater GitHub closeout

- Revalidated synchronized sidecars, the full package and whitespace before publication.
- Published the package and INDEX in content commit `86fba1a5ffb50c8152f49ce851ba52e843742baa`; remote `refs/heads/master` was verified at that commit before the published-state update.
- Updated README, INDEX and current state to `completed, published`. Nothing was posted to X.

## 2026-10-01 — Tri-spine Horseshoe Crab local-ready completion after user reference

Daily Quality Loop
- issue: card 2 initially conflated three short fixed tail-base spines with ordinary lateral marginal spines; a user-supplied close-up resolved the geometry
- priority: biological visual blocker, resolved
- tags: #diagnostic-anatomy #user-reference #local-ready
- cause: the first source comparison was too small to guide a countable card study
- next_action: selected one corrected source per language, reviewed whole canvases and phone size, synchronized sidecars and passed full package QA; the user then adopted the final art and requested cleanup, so nine failed PNGs were recycled with protected hashes unchanged; no Git or X publication
- tomorrow_change: give small diagnostic anatomy its own clear reference and visual area before full-poster generation

## 2026-10-01T21:16:04+09:00 — Tri-spine Horseshoe Crab GitHub closeout

- Revalidated synchronized sidecars, the full package and whitespace before publication.
- Published the package and INDEX in content commit `2a00b1bae4498eec21641f11894ec5a4a69efd86` by a direct push to `origin/master`; remote `refs/heads/master` was verified at that commit before updating published-state metadata.
- Updated README, INDEX and current state to `completed, published`. Nothing was posted to X.

## 2026-10-02T10:19:24+09:00 — Pink Waxcap local-ready completion

Daily Quality Loop
- issue: none; both languages passed first attempt
- priority: clean completion
- tags: #first-pass-visual #crayon-oil-pastel #local-ready
- cause: real cap-stage photographs and British habitat scope fixed before art
- next_action: reviewed both posters at full/phone size, synchronized sidecars and passed package QA
- tomorrow_change: no policy change; retain the sequence

## 2026-10-02T10:35:49+09:00 — Pink Waxcap official evidence confirmed

- User-supplied official 12-page IUCN PDF and species-page capture directly confirm Global VU under A2c+3c+4c, assessed 1 November 2018. Publication year 2019 and erratum map correction remain separate.
- Preserved SHA-256-matched evidence copies; retired only the access caveat in README, sources QA, INDEX, current state and both source replies. Posters and locked/main/story/ALT copy preserved. Package stays completed, local-ready; no Git/GitHub/X mutation. No new learning or unresolved carryover.

## 2026-10-02T22:53:30+09:00 — Pink Waxcap GitHub closeout

- Revalidated synchronized sidecars, full package and staged whitespace before publication. Fixed only whitespace in prompt/Copy Lock files and indentation in historical reference HTML; non-whitespace reference content unchanged and recorded hash refreshed.
- Published package and INDEX in content commit `6e1b9ccbe3ee9d7c6d03d7424852865a0c1c0c63`; remote refs/heads/master verified at that full SHA before state update.
- README, sources QA, INDEX and current state now completed, published. Metadata closeout follows; nothing posted to X.


## 2026-10-03 — Venus Flytrap completed, local-ready

- issue: none in visual/copy production; both first-pass posters accepted without retry.
- priority: none
- tags: #local-ready #copy-lock
- cause: not applicable
- next_action: preserved exact-taxonomy references, old-assessment/indirect-host IUCN caveat and language-matched posting sets; full package and phone/full-size QA passed.
- tomorrow_change: no policy change; continue diversity selection including familiar species with supported discoveries.
- Completed: 2026-10-03T10:19:11+09:00. Git/GitHub/X unchanged.


## 2026-10-03 — Venus Flytrap official evidence confirmed

- Official PDF/page directly confirm Global VU and assessed 30 June 2000. Former indirect-host provenance caveat retired; old Needs Updating assessment retained.
- PDF criteria A1acd, B1+2c ver 2.3 and page abstract A1acd+2c are recorded separately; no inferred correction because criteria are absent from poster/main copy.
- Supplied evidence copies SHA-256-match originals; accepted images, Copy Locks, prompts and main/story/ALT unchanged. Source notes and package/state records updated; local-ready preserved, no Git/GitHub/X action.
- Recorded 2026-10-03T11:15:58+09:00. No new policy change or unresolved production blocker.


## 2026-10-03 — Venus Flytrap GitHub closeout awaiting explicit target approval

- User requested GitHub closeout. Sidecar/full-package and evidence/protected-asset hash checks passed. Removed one trailing blank line from historical Kyoto HTML and refreshed its reference hash; accepted artwork and copy unchanged.
- Content commit `9ed99955aba8aa5d20e05572c7b09bf06f622717` stages only the package and INDEX. Remote master matched `5848971585fb5a89bcb2bba7e72be2132fa8c257` in the pre-push check.
- Automatic approval review rejected `git push origin master` because the broad GitHub request did not explicitly authorize the repository and default branch. No push executed, no workaround attempted. Keep completed, local-ready pending exact target approval.
- Recorded 2026-10-03T19:57:26+09:00; no production-policy change.


## 2026-10-03 — Venus Flytrap content published; metadata closeout authorized

- User explicitly approved direct master push to ryusuke26/animal-infographic-automation after the initial automatic-review rejection.
- Published content commit `9ed99955aba8aa5d20e05572c7b09bf06f622717` and verified exact remote master SHA before marking README/INDEX/current state completed, published. Publication metadata commit follows.
- Sidecar/package and protected-asset/evidence hash checks passed. Unrelated cleanup script excluded. X unchanged; no new production-policy change. Content push is verified; metadata closeout is pending as noted below.
- Recorded 2026-10-03T20:44:25+09:00.

- At 2026-10-03T20:46:18+09:00, automatic approval review rejected the prepared five-file publication-record commit/push, interpreting the approval as limited to content commit 9ed9995. No metadata commit or push executed; no workaround attempted. Prepared local records await explicit authorization.
- At 2026-10-03T20:54:05+09:00, the user explicitly approved committing/pushing the five record files (README, sources QA, INDEX, current state and daily loop) to the same master. These publication records are included in this closeout commit; the earlier authorization blocker is resolved. X publication remains separate.

## 2026-10-04T20:25:55.1358051+09:00 — Banded Archerfish Quality Run

- issue: none in visual/copy production; both languages accepted first pass
- priority: completed, local-ready
- tags: #official-evidence #crayon-pastel #cards-v2
- cause: web fetch failed, but the official dynamic page rendered in the in-app browser and directly exposed Global LC and Date Assessed 16 September 2011
- next_action: bilingual package, source gates, all-nine-string/full-size/phone review, sidecar synchronization and full package QA complete; no Git or X action
- tomorrow_change: one concrete learning — a navigation-only initial browser state can be temporary; a later rendered official species page can settle field-level evidence without a PDF. No policy change or unresolved carryover.


## 2026-10-04T21:24:07+09:00 — Banded Archerfish GitHub closeout

- At the user's request, content commit ff9c07bed9cd9fc6547e7828bdd5096456f0e1f4 was pushed to origin/master and remote refs/heads/master verified at the exact SHA before publication-state update.
- README, sources QA, INDEX and current state now record completed, published. These five publication-record files are included in the closeout commit. Package/sidecar QA and accepted-poster/reference hash checks passed; artwork and factual/posting copy unchanged.
- No new learning or unresolved production blocker. Nothing posted or replied to X. The unrelated one-off tri-spine cleanup script is excluded.

## 2026-10-05T21:41:28+09:00 — Namaqua Chameleon Quality Run

- issue: none; both initial bilingual posters passed visual and mechanical gates
- priority: clean completion
- tags: #first-pass-visual #crayon-oil-pastel #local-ready
- cause: two exact-taxon colour-state photos settled short tail, casque, spaced back spikes and natural terrestrial posture; original museum prose supported heat-related colour
- next_action: completed package, synchronized eight sidecars and preserved dated 2009 LC scope
- tomorrow_change: no policy change; no unresolved carryover

## 2026-10-05T22:48:20+09:00 — Namaqua Chameleon GitHub closeout pending authentication

- User authorized GitHub closeout. Content commit 062d2ed0e4e60c06bf06fb9fd949eeccf2379758 contains the package and INDEX only.
- Package/sidecar/hash checks passed. Final blank lines were normalized for staged whitespace checks, and affected text hashes refreshed; poster pixels and original evidence bytes preserved.
- Git push waited in the credential helper; bounded noninteractive diagnosis confirms desktop Git credentials unavailable. Both stalled task-local attempts were stopped. GitHub connector login is active, but CLI authentication is separate.
- Remote refs/heads/master remains dcf72b34979b930a20e89ab790fd4cb7124acd5b. State remains completed, local-ready; publication records must wait for remote confirmation.
- Resume the already authorized closeout after desktop Git sign-in. Nothing posted to X; unrelated cleanup script excluded.

## 2026-10-05T22:53:48+09:00 — Namaqua Chameleon GitHub closeout completed

- At the user's explicit request, direct push succeeded for content commit 062d2ed0e4e60c06bf06fb9fd949eeccf2379758; remote refs/heads/master verified at the exact SHA.
- Prior authentication wait is resolved. Normal interactive terminal push completed; no lasting transport or authentication configuration override was introduced by this task.
- README, sources QA, INDEX and current state now record completed, published. These five publication-record files are included in the closeout metadata commit. Asset hashes/poster pixels and factual/posting copy remain preserved; final newlines were normalized only for staged whitespace checks.
- No unresolved publication blocker or new policy change. Nothing posted to X. Unrelated one-off tri-spine cleanup script excluded.

## 2026-10-06T20:30:01+09:00 — Giant Clam Quality Run

- Completed 2026-10-06-giant-clam as completed, local-ready. Other invertebrates; tropical Indo-Pacific / shallow western-Pacific reef scene. Three-candidate slate and full-history accepted-name/synonym/alias duplicate gate passed.
- Official IUCN Global CR A2acd, assessed 23 May 2024, published 2024 directly read. Older VU accounts excluded; photos and GBIF settle identity/naming. Two reference downloads took about 14 minutes, then succeeded.
- Both initial crayon/oil-pastel posters accepted; zero retries. Four exact 1024x1536 PNGs, pixel-identical language pairs, nine locked strings, three illustrated explanations, full/342x513 phone review, eight sidecars and package checks pass. Git/GitHub/X untouched.
- issue: none. No new learning/policy change or unresolved carryover.


## 2026-10-06T23:56:06+09:00 — Giant Clam GitHub closeout completed

- User requested GitHub closeout. Package and INDEX published in content commit aeeab1a11aaff03415dc5cb4643996c0d84938d6; exact remote refs/heads/master verified before marking completed, published.
- Full package/X-format and original asset-manifest hash checks passed. Canonical poster pixels, identity/evidence bytes and factual/posting copy preserved; refreshed existing manifest for changed README/QA text only.
- Credential-helper wait resolved by normal interactive terminal push. No lasting authentication or transport settings changed. README, sources QA, INDEX and current state now record completed, published; these five records and refreshed manifest follow in the metadata closeout commit.
- Nothing posted to X. Unrelated one-off tri-spine cleanup script excluded. No unresolved publication blocker or new policy change.


## 2026-10-07 — Monkey Puzzle Quality Run

- State: completed, local-ready; Plants / temperate Andean woodland, South America. IUCN official Global EN, assessed 22 August 2011, published 2013, Needs updating; dated context preserved.
- JA one allowed localized edit separated male/female twig specimens and replaced flower-like cone opening with detached scales/seeds. EN initial accepted. Four exact 1024x1536 PNGs, full/342x513 phone review, nine strings, three illustrated cards, eight synchronized sidecars and package QA passed. No Git/GitHub/X mutation.
- One concrete learning: when reproductive structures normally occur on different trees, two separated twig studies need a visible paper gap; a connecting stem contradicts the claim.
- Issue: none unresolved; carryover: none; no policy change.
- Current run time: 2026-10-07T20:17:02.000+09:00.


## 2026-10-07T21:25:24+09:00 — Monkey Puzzle GitHub closeout

- At the user's explicit request, published package and INDEX directly to origin/master in content commit 2ffd4f6ec4311cb4b9e7d8b686ebc9294f0b04e9; exact remote refs/heads/master verified before marking completed, published.
- Full package QA and all recorded hashes passed. Removed surplus EOF blank lines from nine Markdown files and refreshed their manifest entries; selected image/reference/sidecar bytes and public wording preserved.
- README, QA, INDEX, current state and Daily Quality Loop publication records follow in metadata closeout, with refreshed README/QA manifest entries. Nothing posted to X; unrelated cleanup script excluded.
- No unresolved publication blocker or new learning/policy change. Current run time: 2026-10-07T21:25:24+09:00.

## 2026-10-08 — Western European Hedgehog Quality Run

- issue: none
- Completed bilingual cards-v2 package, both first passes accepted with immediate source gates and full biological/text/medium/phone review. Official NT uses assessment year 2023, not publication 2024. Two exact-taxon references, eight sidecars and package QA pass. Familiar seasonal torpor story adds within-Mammals variety. No policy change or unresolved carryover; Git/GitHub/X untouched.
- Current run time: 2026-10-08T22:23:50+09:00.

## 2026-10-08 — Western European Hedgehog GitHub closeout

- At user request, content commit bd5cea2e7e6be270c3aa75ddf2761bada6e5e9e7 pushed to origin/master and exact remote SHA verified before marking published. Package QA and all 25 asset hashes passed; artwork/public copy unchanged. README/QA/INDEX/current state updated, publication metadata follows in closeout commit. X untouched; unrelated cleanup script excluded. No new quality issue.
- Current run time: 2026-10-08T22:42:03+09:00.


## 2026-10-10 — Lesser Flamingo Quality Run, corrected after user review
- Completed, local-ready; latest official Global NT assessed 7 August 2018, distinct from regional 2025 VU. Canonical Japanese initial restored after exact user-attachment hash match and explicit matching-English request; English localized from that composition, accepted first pass. Prior variants preserved. Full/phone/art/text/source gates pass; full package revalidation passed.
- One concrete learning, superseding the earlier entry: eye visibility alone cannot establish head inversion. The earlier initial-card rejection was insufficiently supported and is withdrawn. Compare the entire neck/head/bill/water pose to real references and separate user-reported video observation from independently reviewed evidence. No new policy gate or unresolved carryover.
- Current revision time: 2026-10-10T19:50:56+09:00.

## 2026-10-12 — European Mantis Quality Run
- Completed 2026-10-12-european-mantis / ウスバカマキリ / Mantis religiosa, Insects, Europe/Africa/Asia with European dry-grassland scene; completed, local-ready. Varied fresh slate compared Fire Salamander and Common Cuttlefish; no duplicate under synonyms/aliases.
- Direct official IUCN Global LC, T44793247A44798476, assessed 18 November 2015/published 2016, Needs updating. NHM/Kyoto names and Potsdam/NABU support foam case, spined forelegs, inner-coxa mark, German egg overwintering and nymph/molt/adult-wing progression.
- Both first-pass built-in crayon/oil-pastel posters accepted, zero retries/repairs; actual prompts image-prompt-ja.md/image-prompt-en.md. Japanese reviewed before English; four exact 1024x1536 PNGs, pixel-identical pairs, three illustrated explanations/nine strings, full/342x513 phone review, eight offline sidecars and package QA pass. No installs or Git/GitHub/X mutation. Timestamp 2026-10-12T20:21:18+09:00.
- One concrete learning / unresolved carryover: IUCN browser downloadMedia timeout 60s overran uninterruptibly to 1809.58s and failed; concurrent second was rejected. Initial sandbox direct route failed DNS immediately. One identified Potsdam direct-media fallback with 35s timeout succeeded about 2.2s for three role-distinct images. Preserve actual overrun, prefer equivalent observed direct-media route, and do not claim browser timeout latency fixed. No new gate/policy change.

## 2026-10-12 — European Mantis GitHub closeout
- User authorized end-of-day GitHub publication. Package and INDEX pushed to origin/master in content commit 7dac95c3a1e34d3b7c48b31047610dcec702af42; exact remote refs/heads/master matched before publication records were updated. README, sources QA, INDEX and current state synchronized 2026-10-12T20:58:50+09:00; metadata follows in a separate commit.
- Sidecar drift: none, package QA and staged whitespace checks passed. Posters and public copy preserved; unrelated cleanup script excluded. Nothing posted or replied to X. No new learning or production-policy change.


## 2026-10-13 — Fire Salamander Quality Run
- Completed 2026-10-13-fire-salamander / ファイアサラマンダー / Salamandra salamandra, Amphibians, Europe/woodland stream; completed, local-ready. Compared Common Cuttlefish and duplicate Welwitschia, scanned latest eight/twenty and full-history names/aliases. No collision for selected taxon.
- Official IUCN T59467A219148292 Global & Europe VU A3ce ver 3.1, assessed 26 July 2022, published 2023 directly rendered; field transcription retained. MME adult/portrait and JLU larva references settle black-yellow stout adult, posterior parotid and brown gilled larva; reproduction varies, most/common scope retained. Cards birth/pattern/gland, main land mating, story aquatic feeding/gill regression/land progression.
- One concrete learning: the Card-3 initial arrow pointed above the eye rather than at the posterior parotid; a single localized removal corrected the explanation without a replacement pointer. All defining structures and copy re-reviewed after the edit; original retained in audit. Actual prompts image-prompt-ja-retry.md / image-prompt-en.md. English first pass accepted.
- Four exact 1024x1536 PNGs, pixel-identical language pairs, nine strings, three illustrated explanatory cards, crayon/pastel/full-size/342x513 phone reviews, eight offline UTF-8 sidecars and all package QA passed. No installs, Git/GitHub/X mutation or publication. No material remaining biological/visual caveat.
- Prior transfer carryover observed on required acquisition: sandbox DNS failed immediately, same identified direct-media route with network-capable execution and 35s timeout succeeded 3.11/1.78/1.83s. Browser download timeout enforcement remains unresolved; no browser export repeated. No policy change/new gate.
- Current run time: 2026-10-13T19:43:53+09:00.

## 2026-10-13 — Fire Salamander GitHub closeout
- User authorized end-of-day GitHub publication. Package and INDEX pushed to origin/master in content commit ecfe170b9d7dc1a1c6ffb3e62ec787a65f763976; exact remote refs/heads/master matched before publication records were updated. README, sources QA, INDEX and current state synchronized 2026-10-13T22:46:01+09:00; metadata follows in a separate commit.
- Sidecar drift: none; full package and staged whitespace checks passed. Posters and public copy preserved. Nothing posted or replied to X. No new learning or production-policy change.

## 2026-10-14T20:18:43+09:00 — Saguaro Quality Run
- Completed 2026-10-14-saguaro / Saguaro / ベンケイチュウ / Carnegiea gigantea, Plants, North America/Sonoran stony desert; completed, local-ready. Compared Common Cuttlefish (prior candidate without blocker) and Arctic Fox; latest eight/twenty and full-history accepted/synonym/form/bilingual alias/slug gates passed.
- Direct official IUCN T152495A121476885 Global LC ver 3.1, assessed 10 May 2010; 2017 map amendment is publication context, Needs updating retained. Kew taxonomy, Japanese botanical-garden name and NPS exact-taxon body/flower/pleat references support locked copy. Cards: rain-storage pleats, night-to-next-afternoon flower, nurse shelter. Main adds shallow roots; story continues pollination/fruit/animal food.
- One learning: exact Card-1 text passed while weather icons pointed to reversed narrow/wide states. One localized removal of icons/arrows corrected the visual implication; all defining features and nine strings rechecked. Actual selected prompts image-prompt-ja-retry.md / image-prompt-en.md; English first pass. Initial Japanese retained in audit.
- Four exact 1024x1536 canonical PNGs, pixel-identical pairs, full/342x513 phone/growth-form/three-card/crayon reviews, eight UTF-8 offline sidecars and pre-image/immediate-source/full package QA passed. No material visual blocker; dated IUCN caveat remains. No dependencies installed, Git/GitHub/X mutation or publication. README/INDEX/current state synchronized.
- Required observed NPS direct-media transfers: sandbox DNS failed 0.09s, network-capable same route with timeout35 succeeded 0.83/0.48/0.56s (1.87s total). Prior browser timeout enforcement remains unresolved; no browser export repeated. Current run time: 2026-10-14T20:18:43+09:00.

## 2026-10-14 — Saguaro GitHub closeout
- User explicitly authorized usual direct push. Package and INDEX published to origin/master in content commit 036b7732da47cce597c7a3cdc050d4d15be249c1; exact remote refs/heads/master matched before published-state records. README, sources QA, INDEX and current state synchronized 2026-10-14T22:23:32+09:00; metadata follows in a separate commit.
- Final sidecar drift: none; full package, all 18 asset hashes, four exact 1024x1536 PNGs, pixel identity and staged whitespace checks passed. Nine trailing Markdown blank lines removed; posters, posting text, Copy Lock, prompts and initial Japanese audit source preserved. Nothing posted or replied to X. No new learning or production-policy change.

## 2026-10-15T18:52:01+09:00 — Common Cuttlefish Quality Run
- Completed 2026-10-15-common-cuttlefish / Common Cuttlefish / ヨーロッパコウイカ / Sepia officinalis, Other invertebrates, eastern Atlantic/Mediterranean shallow sandy-pebbly seabed; completed, local-ready. Compared Arctic Fox and Lion's Mane; latest eight/twenty and full-history accepted/synonym/bilingual alias gates passed. Prior cuttlefish candidate had no blocker; today advanced to official fields and real identity bundle. Fox 2025 DOI directly verified as Europe scope, not Global.
- Official IUCN T162664A939991 Global LC ver 3.1, assessed 15 March 2009, published 2012, Needs updating directly rendered; field transcription retained. WoRMS/ITIS, CAA name table, Monterey Bay Aquarium and three MarLIN exact-taxon references support Evidence/Copy Lock. Cards skin bumps/colour, buoyancy shell, inky eggs; main adds courtship, reply continues thinning egg capsule to adult-like hatchlings/hunting within hours.
- Both initial built-in Image Gen posters accepted, zero retries/local repairs; actual prompts image-prompt-ja.md/image-prompt-en.md. Japanese source/manual review preceded English. Four exact 1024x1536 canonical PNGs, pixel-identical language pairs, nine strings, three illustrated explanations, natural arm/far-eye/tentacle occlusion, crayon/pastel/full/342x513 phone reviews, eight offline UTF-8 sidecars and package QA passed. No dependencies installed, no Git/GitHub/X mutation or publication. README/INDEX/current state synchronized. Dated IUCN caveat retained; no material remaining visual/biological issue.
- Daily Quality Loop issue: none; no new policy/gate/learning. Existing browser timeout enforcement remains unresolved. Required direct-media transfers: sandbox DNS failed 0.06s; same observed URLs in network-capable execution, timeout35, succeeded 1.70/1.19/1.20s (4.09s total). No browser export repeated, no claim of latency repair.
- Current run time: 2026-10-15T18:52:01+09:00.

## 2026-10-15T21:41:02+09:00 — Common Cuttlefish official evidence follow-up
- User-supplied official assessment PDF and current-page capture directly corroborate Global LC, assessed 15 March 2009, published 2012 / T162664A939991. Saved hash-identical originals in package evidence. Entire PDF extracted; relevant assessment/ecology pages rendered and visually inspected.
- Provenance-only update to README/QA/INDEX/current state and manifest. Cover IUCN 2008/copyright 2015 are not assessment years; historical PDF order Sepioloida differs from live Sepiida and is recorded verbatim. PDF excludes Baltic Sea; existing package already uses eastern Atlantic/Mediterranean. No public correction needed. All 24 existing assets unchanged, manifest now 26; dated Needs updating caveat retained. Completed, local-ready; no Git/GitHub/X mutation.
- No new production learning/gate. Current run time: 2026-10-15T21:41:02+09:00.

## 2026-10-15T21:48:39+09:00 — Common Cuttlefish GitHub closeout
- User explicitly requested GitHub reflection after reporting their own X publication. Package and INDEX, including supplied official PDF and page capture, published to origin/master in content commit eec58cc098cc57319de7653be42aae55b02399b9; exact remote refs/heads/master verified before published-state updates.
- README, sources QA, INDEX and current state now record completed, published; metadata follows in a separate commit. Full package QA, all 26 asset hashes, four exact 1024x1536 PNGs, direct/posting pixel identity, sidecar sync (0 updated) and staged whitespace checks pass. No adopted artwork, public copy, Copy Lock, prompts or evidence originals changed; no unrelated changes found, no new production learning/policy change.
- X publication: user reported that they had already posted on X. Post URL, posting time and Japanese/English publication scope were not supplied or independently verified. The assistant did not post or send replies.
- Current run time: 2026-10-15T21:48:39+09:00.

## 2026-10-17 — Bearded Vulture Quality Run
- Completed 2026-10-17-bearded-vulture, Birds, Europe/Asia/Africa mountain range with Pyrenean ledge scene; completed, local-ready. Compared Marine Iguana and Lion's Mane; Saiga excluded as completed. Full-history synonyms/aliases pass; prior candidate advanced to direct Global/date and exact-taxon references. Latest eight/twenty scanned; mountain scavenger/bone processing/cosmetic coloration add within-group/habitat variety.
- IUCN official Global NT A2cde ver 3.1, T22695174A154813652, assessed 26 July 2021/published 2021 directly rendered and transcribed. Avibase names and VCF biology/three real references support locked cards, vertebra-sized bone capability and juvenile-to-adult feather story; staining reason explicitly uncertain.
- Both initial built-in crayon/pastel posters accepted, zero retries/repairs. Japanese reviewed before English; actual prompts image-prompt-ja.md/image-prompt-en.md. Four exact 1024x1536 PNGs, pixel-identical pairs, nine strings/three illustrated numbered cards, natural occlusion, full/342x513 phone review, eight offline sidecars, 24 asset hashes and package QA pass. No Git/GitHub/X mutation/publication.
- Daily Quality Loop issue: none; no new learning/policy/gate. Existing downloadMedia timeout issue unresolved. Actual required acquisition: sandbox direct-media DNS 0.12s; network-capable same URL HTTP 403 under 2s; one current-pageAssets alternative, exactly three observed/visually checked photos, succeeded 4.277s. No repeated export or timeout-fix claim.
- Current run time: 2026-10-17T11:22:12+09:00.

## 2026-10-17 — Bearded Vulture authorized GitHub closeout
- User explicitly authorized commit and push via voice chat. Package and INDEX published in content commit 6b97f65a73fcac6f3598b4e9473dab4e0a774c58; exact remote refs/heads/master verified before published-state metadata.
- README, sources QA, INDEX, current state and this closeout record now mark completed, published on GitHub; metadata follows separately. Full package QA, all 24 asset hashes, four exact 1024x1536 PNGs/pixel-identical language pairs, eight synchronized sidecars (zero drift), and staged whitespace checks passed. Accepted art, public copy, Copy Lock, prompts and evidence unchanged. No unrelated files included; no new production learning or policy change.
- X posting/replies not authorized or performed; no X publication inferred.
- Current run time: 2026-10-17T20:57:16+09:00.

## 2026-10-18T21:17:11+09:00 — Marine Iguana Quality Run
- Completed 2026-10-18-marine-iguana, Reptiles, Galapagos/Ecuador volcanic shore; completed, local-ready. Compared Fennec Fox and Red Cage fungus; replaced unchanged Lion's Mane blocker. Latest eight/twenty and full-history synonym/alias gates pass; prior Marine Iguana candidate advanced to direct Global/date and real identity references.
- Official IUCN T1086A177552193 Global VU A2abce+4abce ver 3.1, assessed 1 December 2019, published/assessor-name erratum 2020 directly rendered and transcribed. Reptile Database/Japan MOE names and two GCT real photos support locked identity. Cards algae/salt/sun; main adds low-tide small individuals, story underwater heartbeat and cold-night aggregation.
- Both initial built-in crayon/pastel posters accepted, zero retries/repairs. Japanese reviewed before English; actual prompts image-prompt-ja.md/image-prompt-en.md. Four exact 1024x1536 PNGs, pixel-identical pairs, nine strings/three illustrated numbered cards, natural occlusion, full/342x513 phone review, eight offline sidecars and package QA pass. No installs or Git/GitHub/X mutation/publication.
- One concrete learning, ops-friction: pageAssets is also subject to uninterruptible latency. Sandbox direct-media DNS failed 0.05s; same observed URL network-capable HTTP403 0.69s; one pageAssets alternative for exactly two checked photographs succeeded but took 1535.105s. No exposed cancellation/timeout, duplicate export or latency-fix claim. Reuse first bundle; next required acquisition records actual wait without separate benchmarking. No new policy/gate.
- Current run time: 2026-10-18T21:17:11+09:00.

## 2026-10-18T21:55:01+09:00 — Marine Iguana authorized GitHub closeout
- Human user explicitly confirmed commit/push via voice chat; authorization relayed to this production chat. Package and INDEX published in content commit d794136b90d86fc2ea83a4cd9856261369c550e7; exact remote refs/heads/master and local/tracking values matched before published-state metadata.
- README, sources QA, INDEX, current state and this closeout record mark completed, published on GitHub; metadata follows in a separate commit. Full package QA, eight sidecars (zero drift), all 23 protected asset hashes, four exact 1024x1536 PNGs and direct/posting pixel identity pass. Completed artwork, public copy, Copy Lock, prompts and evidence unchanged; no unrelated changes or new production learning/policy changes.
- No X posting/reply authorization or action; no X publication inferred. Existing browser reference-export latency carryover unchanged.
- Current run time: 2026-10-18T21:55:01+09:00.
- Closeout hash detail: seven Markdown working copies normalized CRLF to the already-published Git LF; manifest refreshed. All 23 local/Git-blob hashes now agree; images, public text content, references and sidecars preserved. No new production policy/gate.

## 2026-10-19 — Fennec Fox Quality Run
- Completed 2026-10-19-fennec-fox, Mammals, North Africa / Saharan sandy dune margin; completed, local-ready. Latest eight/twenty scanned; full-history associated names and aliases pass. Familiar fox's furry soles and den/family story add within-group variety; desert recurrence weighed. Venus Flytrap duplicate excluded, Elephant Beetle contrasting reference lead, unchanged Red Cage replaced.
- Official IUCN T41588A46173447 Global LC ver 3.1, assessed 22 July 2015/published 2015, Needs updating directly rendered/transcribed. MDD/Kyoto names and two SDZ real photos support Evidence/Copy Lock. Cards soles/ears/den; main adds fruit/roots; story adds mother care and father provisioning.
- Both initial built-in crayon/pastel posters accepted, zero retries/repairs. Actual prompts image-prompt-ja.md/image-prompt-en.md; Japanese reviewed before English. Four exact 1024x1536 PNGs, pixel-identical pairs, nine strings/three illustrated cards, natural anatomy, full/342x513 phone/style review, eight offline sidecars and package QA pass. No installs or Git/GitHub/X mutation/publication.
- Daily Quality Loop issue: none; no new learning, gate or policy change. Existing browser export latency remains unresolved. Required observed direct-media acquisition: sandbox DNS 0.046s/0.000s; network-capable same URLs with timeout35 succeeded 0.515s/0.078s, 0.593s total. First two-photo bundle reused; no browser export or benchmark.
- Current run time: 2026-10-19T20:37:40+09:00.

## 2026-10-19T22:51:50+09:00 — Fennec Fox authorized GitHub closeout
- Human user requested today's GitHub processing and reconfirmed proceeding. Existing destination ryusuke26/animal-infographic-automation/master and package26 + INDEX/current-state/daily total29 paths verified. Earlier unspecified destination/scope rejection addressed with concrete read-only evidence; scoped content push succeeded.
- Package and INDEX published in d18469d78cf441c196c2ae6f2338329cf76d4e16; actual remote refs/heads/master verified before completed,published metadata. Current-state/daily and package/INDEX publication records follow separately.
- Full package QA, eight sidecars (zero drift), 25 local/staged Git-blob hashes, four exact 1024x1536 PNGs and language-pair pixel identity passed. Text line endings normalized to Git LF and manifest refreshed; artwork/public copy/Copy Lock/prompt content preserved. No unrelated changes, no new production learning/gate/policy.
- User reported checking official IUCN homepage and confirming 2015 LC; attributed corroboration agrees with existing direct fields, no new assessment or supplied evidence claimed. No X post/reply performed or publication inferred. Existing browser latency carryover unchanged.


## 2026-10-20T19:58:40+09:00 — Four-eyed Fish Quality Run
- Completed 2026-10-20-four-eyed-fish, Fishes, northern South America/Trinidad with north Brazilian tidal mangrove scene; completed, local-ready. Latest eight/twenty and full-history aliases checked. Two divided eyes, scoped red-algae diet and live birth cards; story adds tidal creek progression. Official Global LC assessed 10 April 2020/published 2022 directly rendered, superseding Academy's older uncertain status.
- Both initial crayon/pastel posters accepted, zero retries/repairs; JA full/phone review before EN. Four exact 1024x1536 PNGs, pixel-identical pairs, nine strings, three illustrated cards, identity/style/full/phone gates, eight offline sidecars and package QA pass. No Git/GitHub/X mutation/publication.
- issue: none; no new learning/policy/gate. Existing browser latency remains unresolved. Required observed direct-media transfer: sandbox DNS 0.062s/0.000s; same URLs network-capable timeout35, 0.704s/0.656s (1.360s total), first bundle reused; no browser export or latency-fix claim.

## 2026-10-21T21:14:32+09:00 — Eurasian Beaver Quality Run
- Completed 2026-10-21-eurasian-beaver / ヨーロッパビーバー / Castor fiber, Mammals, northern Eurasia / northern European willow-bank freshwater river; completed, local-ready. Familiar animal's conditional no-dam life adds rodent/body/story variety; Europe/water recurrence weighed against latest eight/twenty. Compared Wrinkled Peach (direct Europe VU, not Global) and Sky-blue Mushroom (preliminary/name issue). Full-history names/aliases/MDD associated-name gate passed.
- Official IUCN T4007A197499749 Global LC ver3.1, assessed 10 September 2016; 2021 amendment publication separately recorded, field transcription saved. NatureScot, Beaver Trust, ASM/MDD exact-taxon photos, Japanese municipal name and ADW support lock. Cards no-dam/iron teeth/dry burrow, main predator refuge, story northern autumn-to-winter food cache.
- Both first-pass built-in crayon/pastel posters accepted, zero retries/repairs. Japanese immediate source/full/342x513 phone review before English. Four exact1024x1536 PNGs, pixel-identical language pairs, nine strings/three illustrated explanations, natural limb occlusion, eight offline sidecars and package QA pass. Actual prompts image-prompt-ja.md/image-prompt-en.md. No material blocker or user adoption claim. No installs or Git/GitHub/X mutation/publication.
- Issue: none; no new learning/gate/policy. Historical browser media timeout remains unresolved. Required acquisition: sandbox DNS0.110s, IUCN HTTP403 about1.07s; one observed Beaver Trust direct alternative2.766s and distinct ASM body1.469s with timeout35. No browser export/duplicate transfer/benchmark or latency repair claim.

## 2026-10-21T21:36:26+09:00 — Eurasian Beaver regional evidence follow-up
- User-supplied official Europe PDF and current-page screenshot saved hash-identically in package evidence. Image-only PDF13 pages rendered/surveyed; complete cover and assessment pages visually read. Europe LC ver3.1, assessed7 February2023, published2024, T4007A218566456; PDF generated20 October2026 separately recorded.
- Live official Global record T4007A197499749 independently re-rendered: LC, assessed10 September2016, amended2021. Different scopes; no contradiction or public correction. Existing23 assets/public copy/selected art preserved unchanged; manifest expanded with provenance. Completed, local-ready; no Git/GitHub/X mutation/publication. No new learning/gate/policy.


## 2026-10-21T21:51:38+09:00 — Four-eyed Fish and Eurasian Beaver authorized GitHub closeout
- Human user requested both packages at end of day and explicitly approved content-preserving storage normalization. Verified existing repository ryusuke26/animal-infographic-automation/master and60-path scope; base local/tracking/actual remote ebf7cf9. Content commit 713f75fc0bf31b08ddd690d5730399bb0d71d3ce published the57 package files plus INDEX; actual remote refs/heads/master verified before updating published-state records. This metadata follows separately.
- LF normalization24 text files (no prose changes or trailing-blank cleanup), refreshed manifests, both package QA,16 sidecars zero drift,53 local/staged/committed Git-blob hashes,8 exact1024x1536 PNGs and per-language pixel identity passed. Beaver Europe assessment PDF/page capture and all accepted art/public text preserved; Global2016/Europe2023 evidence remains separate.
- State completed,published on GitHub. No X post/reply or account action performed, no user X publication inferred. No unrelated changes/new production learning/gate/policy. Historical browser media-export latency remains unresolved.

## 2026-10-22 — Sensitive Plant Quality Run
- issue: none. Initial bilingual crayon/pastel posters accepted, zero retries/repairs; completed, local-ready. Full/342x513 phone/identity/text/style, immediate source gates, eight offline sidecars and package QA passed. Water-powered leaf closure / flower head / night cards; 2022 grasshopper experiments continue in story; official Global2010LC/date retained separately from2012 publication. No new learning/gate/policy or Git/GitHub/X mutation.
- Existing browser-export latency unresolved. Required observed direct-media transfers: sandbox DNS0.078s/0.000s; same URLs timeout35 network-capable Eden2.125s, Saitama0.203s. First two-reference set reused, no export/benchmark/latency-fix claim. Run time 2026-10-22T22:18:02+09:00.

## 2026-10-22T22:42:23+09:00 — Sensitive Plant authorized GitHub closeout
- Human user requested today's package commit/push and will handle X posting personally. Verified ryusuke26/animal-infographic-automation/master, base7afafe9 and exact29-path scope. Content commit `7f900a2953c5d05c531a58f3dbc87d9f117aca5a` published27 paths(package26+INDEX); actual remote verified before separate five-file publication metadata.
- Package QA, eight sidecars zero drift,23 local/staged/committed asset hashes, four exact1024x1536 PNGs and pixel identity passed. Text alreadyLF, no normalization/manifest/public asset changes. No unrelated changes, X action, inferred user posting result or new production learning/gate/policy. Historical browser latency carryover remains unresolved.

## 2026-10-23T12:06:20+09:00 — Atlantic Puffin Quality Run
- Completed 2026-10-23-atlantic-puffin, Birds, North Atlantic; completed, local-ready. Official Global2018VU date/scope directly confirmed; full-history alias/latest-eight/twenty diversity gates pass. Cards seasonal bill / underwater wing-foot swimming / burrow-one egg; main winter offshore, story fish deliveries into night fledging.
- One concrete visual learning: seasonal adult inset needs its own color/covering check. JA right nonbreeding head retained yellow highlights against Cornell adult reference; one local edit removed vivid yellow and grayed cheek, then all defining features/text/style rechecked. EN initial accepted. No new policy/gate.
- Four exact1024x1536 PNGs, pixel-identical pairs, nine strings/three illustrated cards, full342x513 phone/crayon-pastel review, eight offline sidecars and packageQA pass. Two attributed rendered screenshot views used after DNS/direct403; not claimed original media. Existing browser export latency unresolved; no export/benchmark. No installs, Git/GitHub/X mutation/publication or user adoption claim.

## 2026-10-23T23:39:05+09:00 — Atlantic Puffin regional evidence follow-up
- User PDF/capture confirms Europe EN, assessed18December2020/published2021, T22694927A166290968. Global official live page independently rechecked2018VU. Different scopes, no public correction. Supplied PDF19 pages extracted; relevant complete pages rendered/read. Europe justification EU28LC kept separate. Original PDF/capture saved hash-identically, old25 manifested assets unchanged, provenance records refreshed. Completed, local-ready; no new learning/gate/policy or Git/GitHub/X mutation/publication.

## 2026-10-24T11:05:26+09:00 — Turkey Tail Quality Run
- Completed 2026-10-24-turkey-tail, Fungi and lichens, widespread/North American temperate hardwood-log scene; completed, local-ready. Four-candidate slate/latest-eight/twenty/full-history alias gates pass. Familiar flat attached fans and wood-internal reproduction add variety.
- Intentional no-confirmed-global-assessment exception: current official specialist initiative Proposed, not a published category; IUCN live search redirected to sign-in, official-domain synonym searches no assessment found. Assessed indigo milk cap, stag beetle and caecilian screened but naming/scope/identity not locked. Conservative2026 footer, no NE/LC or proof-of-absence assertion; yesterday assessed GlobalVU.
- Both first-pass built-in crayon/oil-pastel posters accepted, zero retries; actual image-prompt-ja.md/image-prompt-en.md. Japanese immediate-source/full/342x513 phone acceptance preceded English; English same gates. Four exact1024x1536 PNGs, pixel-identical pairs, nine strings/three illustrated explanations, eight offline sidecars,23 hashes and packageQA pass. Pore enlargement/mycelium cutaway qualitative, no material visual blocker/user adoption.
- Daily Quality Loop issue: none; no new learning/gate/policy. Required two-photo transfer sandboxDNS0.078/0.000s; network-capable same observed URLs timeout35 succeeded3.781/3.484s, total7.265s. First usable bundle reused; no browser export or benchmark. Historical media-export latency unresolved. No dependency installs or Git/GitHub/X mutation/publication.
Current run time: 2026-10-24T11:05:26+09:00.

## 2026-10-24T11:16:59+09:00 — Atlantic Puffin authorized GitHub closeout
- Human explicitly requested voice commit/push and resumption. Destination ryusuke26/animal-infographic-automation/master verified. Content efa21e22bd72bfedf377e9cd3622716f2859e516 already published32 paths(package31+INDEX); actual local/tracking/remote matched on resume. This separate five-file metadata commit closes publication records only; Turkey Tail26 files and its shared records excluded/preserved locally.
- Package QA, eight sidecars, all28 local/committed hashes, four exact1024x1536 PNGs and pixel identity pass. Earlier7 LF normalizations and8 extra-EOF-blank-line removals changed storage only; prose/art/prompt/copy/evidence content preserved. Global2018VU and Europe2020EN separate. No new learning/gate/policy; historical media-export latency unresolved. Completed,published on GitHub; no X action.
## Authorized GitHub closeout — 2026-10-24T21:45:52+09:00
Human explicitly authorized Turkey Tail commit/push, 'push too' and 'as usual', via trusted voice delegation. Destination ryusuke26/animal-infographic-automation/master independently verified; prior local/tracking/actualremote69b4f406a157889e99aef02b477a45c62e11cecd. Exact29-path union: package26 + INDEX/current-state/daily3. Content commit 7b19aca8bf57595b068157a793c60b30c52f2d4b published27 paths(package26+INDEX); independently queried actualremote, localHEAD and origin/master all matched before this five-file metadata update.
PackageQA and eight zero-drift sidecars passed; all23 local/staged/content-committed hashes, four exact1024x1536 PNGs and pixel-identical language pairs verified. Seven extra EOF blank lines removed and manifest CRLF aligned to LF; manifest refreshed. Storage-only changes preserve artwork, public text, locked copy, prompt content, references and evidence. Conservative no-confirmed-global-assessment/Proposed caveat preserved. No X post/reply/account action. No new production learning/policy/gate.
State: completed, published on GitHub. Separate metadata commit records publication only.

## 2026-10-25 — Spotted Garden Eel Quality Run
- Completed, local-ready. Official Global LC/date2016 directly read, field transcription separates publication2019. Four-candidate/latest-eight/twenty/full-history naming gates passed. JA one localized card3 edit; EN initial accepted; all defining features, physical crayon medium, nine strings/three illustrated explanations, full/342x513 phone QA, four1024x1536 PNGs/pixel identity, eight sidecars and full packageQA pass. No Git/GitHub/X mutation/publication or installs.
- One concrete learning: a retreat arrow paired with a downward-pointing snout can falsely imply head-first diving; corrected card3 to horizontal head plus body entering its existing burrow tail-first. All defining features rechecked; no new gate/policy.
- Existing browser-export latency unresolved. Real acquisition sandboxDNS0.141/0.000s; network timeout35 Churaumi0.234s returned HTML (preserved as .html.bin), Academy JPEG0.922s and one already identified Museum alternativeJPEG0.922s succeeded. Reused first usable pair, no browser export, duplicate transfer, benchmark or latency-fix claim.
- Current run time: 2026-10-25T21:08:50+09:00.


## 2026-10-26T19:34:52+09:00 — Ginkgo Quality Run
- Completed 2026-10-26-ginkgo / イチョウ / Ginkgo biloba, Plants; native China (Zhejiang), cultivated temperate autumn branch. Candidate slate Ginkgo/Luna Moth/American Burying Beetle, recent-eight/twenty diversity and full-history aliases checked. Official Global EN B1+2c ver2.3 assessed1January1998/published1998, Needs updating, direct field transcription. Kew/NC State/Tsukuba identity and claims.
- Chosen gold/indigo woodblock-inspired print emphasizes fan leaves/forked veins and fleshy-coated seeds. Both initial built-in posters accepted, zero retries; actual prompts image-prompt-ja.md/image-prompt-en.md. JA full/phone acceptance before EN, same gates. Four exact1024x1536 PNGs, pixel-identical pairs, nine strings/three illustrated explanatory cards, eight offline sidecars and final packageQA pass. Initial README-only backup-link omission corrected; no copy/art changes. No material blocker/user adoption.
- Issue: none; no new production learning/gate/policy. Historical browser export latency unresolved. Three observed direct-media references: sandbox DNS0.125/0.000/0.000s; same URLs network-capable timeout35 success1.500/1.719/1.641s (4.860s). First set reused, no browser export/benchmark/duplicate success or latency repair claim. Completed local-ready; no dependencies installed, no Git/GitHub/X mutation or publication.

[weekly-style-review: 2026-W44] completed — Viewed accepted Japanese posters together at comparable300x450 size: 2026-10-20-four-eyed-fish, 2026-10-21-eurasian-beaver, 2026-10-22-sensitive-plant, 2026-10-23-atlantic-puffin, 2026-10-24-turkey-tail, 2026-10-25-spotted-garden-eel, 2026-10-26-ginkgo; today's English also checked full/phone for pairing. Diagnostic eyes/tails/fans/growth forms remain distinct, illustrations explain mechanisms and seasonal changes, and headings remain clear though long explanatory copy warrants full-size reading. Six pastel treatments are coherent; the dark indigo/gold carved-ink ginkgo adds an observable medium/palette contrast while preserving leaf/seed identity. Audience reaction data unavailable; visual assessment only, no engagement gain claimed. Next adjustment: none.


## 2026-10-26T21:20:05+09:00 — Ginkgo supplied-evidence verification
- Supplied7-page translated IUCN HTML/print PDF and official screenshot match existing GlobalEN B1+2c ver2.3, assessed1January1998/published1998, Needs updating. All pages extracted; relevant complete pages1-3 rendered/read. PDF inner generation20October2026/browser-print26October2026/copyright2024 kept distinct from assessment1998. Original files saved hash-identically. No public copy/art changes; all original24 protected assets unchanged. README/sourcesQA/INDEX/current-state provenance updated, manifest expanded. Completed local-ready; no Git/GitHub/X mutation/publication, no new learning/gate.


## 2026-10-26T21:28:57+09:00 — Spotted Garden Eel / Ginkgo and workflow authorized GitHub closeout
Human voice requested commit/push for Ginkgo, yesterday's Spotted Garden Eel and seven saved species-led-style/weekly-reflection workflow files; trusted delegation conveyed explicit authorization and exact scope. Read-only verified master/origin ryusuke26/animal-infographic-automation, base actualremote/local/tracking6a29a51b8af2afc6af99597ee476fb7b4f2dd399. Exact69 paths(packages61+INDEX1+workflow7); no unrelated scratch/comparison work included. Content62 paths published in 4d85004db0679c9ff9ca00254d7dd8df4112ef40; workflow7 in 04b2f5680a064cfc8117de88ed8ce370affdfb1b; first normal push exit0, independent actualrefs/heads/master/localHEAD/origin/master all matched 04b2f5680a064cfc8117de88ed8ce370affdfb1b.
Both full packageQA and16 zero-drift sidecars passed;8 exact1024x1536 canonical PNGs/pixel-identical language pairs,55 local/staged/committed asset hashes confirmed. All text alreadyLF, no normalization/trim/manifest/public-content change. Native trailing/EOF whitespace in saved raw HTTP evidence retained byte-identically; only that evidence excluded from prose whitespace lint. Ginkgo translated HTML/print PDF and screenshot evidence included; assessment1998/EN/ver2.3/Needs updating preserved. Species-led art choice and2026-W44 completed weekly pointer preserved. No new learning/gate/policy; historical browser latency unresolved.
State: completed, published on GitHub. This separate publication metadata update follows verified remote content. No X post/reply or live automation setting change.


## 2026-10-27T21:06:54+09:00 — Common Flying Dragon Quality Run
- Completed2026-10-27-common-flying-dragon / ジャワトビトカゲ / Draco volans, Reptiles, Indonesia Java/Bali river-edge secondary forest. Official live GlobalLC ver3.1, assessed26May2017/published2018, trendUnknown; modern species limits control identity. Exact-taxon Bali female references, full-history aliases and recent-eight/twenty/slate checks completed.
- First-pass Japanese accepted before English; both accepted without retry. Crayon/oil-pastel strokes across hero/cards; five defining features, natural limb occlusion, nine strings/three illustrated numbered explanations and full/342x513 phone reviews pass. Four exact1024x1536 PNGs, pixel-identical pairs, eight offline sidecars,24 asset hashes and full packageQA pass. Card1 qualitative rib schematic; fine text benefits full PNG. Completed local-ready; no user adoption claimed.
- Issue:none; no new learning, gate or policy. Historical browser-export latency remains unresolved; real3 direct transfers sandboxDNS0.117/0.005/0.004s, network-capable timeout35 success1.466/0.471/0.451s, first bundle reused. No browser export/duplicate success/latency-repair claim. Weekly2026-W44 ledger already complete and not duplicated. No dependency installation, staging/commit/push, GitHub or X publication.
- Current run time: 2026-10-27T21:06:54+09:00.


## 2026-10-27T23:17:42+09:00 — Authorized live automation prompt synchronization verified
- Human explicitly authorized today's Common Flying Dragon package and automation instruction-update records for GitHub commit/push via voice chat; trusted delegation conveys that scope. Exact repository origin=https://github.com/ryusuke26/animal-infographic-automation.git, branch master, actualremote/localHEAD/tracking preflight7c7ce35542b0df635811220222540fe9d04a1acd.
- The voice chat completed live automation_update and verified unchanged non-prompt fields. This closeout independently read automation-2's saved TOML: ACTIVE and normalized prompt exactly equals automation-2-updated-prompt.md, SHA-256cdffd045c3e27305c30e3b625a43664a21ed4e3bb93db08ed92bbfcef9c004bf; species-led medium choice/reason/weekly-reflection instructions present, old universal crayon mandate absent. Canonical file already committed in04b2f56 and unchanged at HEAD; its live application is what this dated record adds.
- Current accepted JA/EN crayon/oil-pastel artwork remains as decided by the user; no collage trial or regeneration. No new rule/learning. No schedule/model/notification/destination change or home-config import. PackageQA/eight zero-drift sidecars/four1024x1536 PNGs/pixel pairs/24 manifest hashes/Git-clean bytes pass before staging. Ten package text files normalized CRLF toLF and manifest refreshed; seven protected Markdown hashes changed only for line endings, binary images/references/eight sidecars preserved. X posts/replies remain outside authorization. Publication state follows only after independently verified remote content.


## 2026-10-27T23:21:00+09:00 — Common Flying Dragon and automation-record GitHub closeout
- User-authorized exact30-path union published package27+INDEX in871d107eb92429c716e485dc79f96a17f5a41c1a, then2 workflow record files in3d93269c035ce6cfc6764383a2771dce7f9c2607. Canonical species-led instruction already committed in04b2f56; independent live/saved prompt match recorded, ACTIVE and protected settings unchanged. First normal push completed; actualrefs/heads/master/localHEAD/origin/master independently matched3d93269c035ce6cfc6764383a2771dce7f9c2607, worktree clean before this separate metadata update.
- PackageQA,8 zero-drift sidecars,4 exact1024x1536 PNGs/pixel pairs,24 local/staged/content/current-commit hashes and whitespace pass. Ten package text files normalizedCRLF toLF, manifest refreshed7 protected text hashes; logical public copy, artwork, real references and sidecars preserved. Today's crayon/oil-pastel design retained by user; no collage trial/regeneration. No unrelated paths, home-config import, live-setting mutation or X post/reply. No new production learning or gate; existing browser latency carryover unchanged.
State: completed, published on GitHub. This separate metadata commit follows verified remote content.


## 2026-10-28 — Giant African Millipede Quality Run
- Completed, local-ready 2026-10-28T20:51:57+09:00; Other invertebrates / eastern-southeastern African woodland. Paired-leg double rings, detritus diet and protective coil; main droppings, story pore secretion. Evidence/Copy Lock before art; official Global2017LC/published2021, two real keeper photos. Both initial layered-collage posters accepted, zero retries; nine strings/three illustrated numbered explanations, all defining features/natural occlusion, full/phone, four exact1024x1536 pixel pairs,8 offline sidecars and packageQA pass. No Git/GitHub/X mutation/publication.
- issue: none. Initial README omitted sidecar links, deterministically completed within ordinary closeout; no new learning, gate or policy. Historical media-export latency unresolved. Observed direct keeper-photo timeout30 transfers0.343/4.938s, first bundle reused; no benchmark or latency-fix claim.
- Weekly pointer: 2026-W44; existing completed ledger marker re-read, exactly one; no duplicate reflection. No measured engagement data accessed.


## 2026-10-28T21:53:34+09:00 — Giant African Millipede authorized GitHub closeout
Human voice authorized today's package/records; exact29-path scope, contenta664dff, production-recordb6ba3b9, normal push and independent actualremote/local/tracking equality verified before metadata.25 local-staged-committed asset hashes,4 exact1024x1536 pixel pairs,8 zero-drift sidecars/fullQA pass.13 text files alignedLF with logical copy preserved. Completed,published on GitHub; accepted art/evidence/copy unchanged; no X action, new learning or policy. WeeklyW44 pointer retained once; historical media-export latency unresolved.


## 2026-10-29T21:55:09+09:00 — Spotted Salamander Quality Run
- Completed2026-10-29-spotted-salamander, local-ready; Amphibians/eastern North American spring pond. Official global2020LC/published2022 directly rendered, two INHS identity photographs, Evidence/Copy Lock before art. Nocturnal gouache bilingual pair; cards algae/spring pond/day-night, main oxygen/story gilled larval development. Four exact1024x1536 PNGs/pixel pairs,9 strings/3 illustrated cards,full/342x513 phone,8 offline sidecars/full packageQA pass. JA one fresh retry, EN zero; no user adoption claim or Git/GitHub/X action.
- issue: initial near forefoot had5 digits despite correct limb count, plus localized extra card2 text. Magnified check matched Virginia DWR/NPS four-front/five-hind evidence; changed planned text edit to fresh retry before execution. All five defining features rechecked. One learning: inspect exposed digits by limb region, not merely the number of limbs. Existing gate/retry sufficient; no policy change/new checklist.
- Carryover: historical browser-export latency unresolved. Observed direct-media timeout35 adult2.441s/eggs0.537s after sandboxDNS0.112/0.004s; first usable set reused, no export/benchmark/latency-repair claim. Weekly2026-W44 ledger re-read, exactly one completion; reused without duplicate review. No measured engagement data accessed.
- Current run time: 2026-10-29T21:55:09+09:00.

## 2026-10-29T22:04:31+09:00 — Spotted Salamander rejected-image cleanup
User authorized deletion of the single rejected initial Japanese package PNG. Exact file moved to Windows Recycle Bin, obsolete README link removed, sources QA/current state/27-asset manifest synchronized. Four accepted PNGs and all posting sidecars unchanged; local-ready, no Git/GitHub/X action.

## Authorized GitHub closeout — 2026-10-29T22:08:33+09:00
Human requested today's Spotted Salamander cleanup and usual Git closeout in the active voice conversation. Exact scope31paths: package28+INDEX+current-state+daily. Failed initial package PNG moved to Windows Recycle Bin; four accepted images unchanged. Content3b3d170 and production-record7565eb0 normally pushed to existing origin/master; independently queried actual remote, local HEAD and tracking all match 7565eb0d3f7fe660bc8ac74a28012b0409205489 before this publication metadata. Full packageQA,27 local/staged/committed asset hashes and whitespace pass. No dependency or credential/config changes. User reports X already posted; URL/language/image not independently verified, assistant no X action. WeeklyW44 ledger remains once; historical browser-export latency unresolved. This metadata records completed,published on GitHub.

## 2026-10-30 — Bare-nosed Wombat Quality Run
Completed2026-10-30-bare-nosed-wombat, Mammals/Australia-Oceania, local-ready. Screened wombat/hoopoe/wētāpunga, excluded completed Welwitschia; latest-eight/twenty and full-history aliases checked. IUCN directly rendered T40556A258654868 GlobalLC assessed11October2024/published2025; cards-v2 locks and pre-imageQA preceded built-in art. Earthy linocut one JA/EN pair. One concrete learning: tooth-growth studies must preserve a normal working bite, not imply unchecked overgrowth. Initial Japanese card3 long unopposed incisors contradicted functional morphology; sole localized Image Gen retry corrected to small opposed cutting edges, all five defining features rechecked before English initial accepted. No added rule/gate. Four exact1024x1536 canonical PNGs/pixel pairs, nine strings/three illustrated explanations, full/342x513 phone review, eight offline sidecars/packageQA. Qualitative diagrams, no material blocker/user adoption claim. Actual prompts image-prompt-ja-retry.md/image-prompt-en.md; initial rejected package PNG later recycled at user request, accepted assets preserved. Current-week2026-W44 ledger re-read exactly one completed entry, reused with no duplicate review or invented reactions. Historical browser-export latency unresolved: actual observed Museum transfer sandboxDNS immediate, same URL timeout35 network success0.688s; later lazy-photo DOM read timed out, first usable photo reused. No browser export/benchmark/duplicate download, dependencies installed or Git/GitHub/X mutation/publication. Finished 2026-10-30T12:41:41+09:00.


### Bare-nosed Wombat authorized cleanup and closeout — 2026-10-30T23:57:21+09:00
Human requested failed-image removal and usual Git closeout, then confirmed scope. Exactly1 rejected regular package PNG moved to Windows Recycle Bin; four accepted images and24 remaining protected asset hashes unchanged. Initial phone audit evidence/cache preserved. Stale README link and manifest entry removed. Read-only actual origin/master/local/tracking all5628f96; exact30paths(package27+INDEX/current-state/daily), no unrelated files. Scoped content/record publication pending, then separate publication metadata. No new learning, policy or weekly review; W44 ledger remains once; historical browser-export latency unresolved. No X action.


## Authorized GitHub closeout — 2026-10-31T00:00:29+09:00
Human requested today's failed-image removal and usual Git closeout in the active voice conversation, then confirmed the scope. Exactly1 rejected package PNG moved recoverably to Windows Recycle Bin; four accepted images, eight sidecars and24 remaining protected assets preserved. Initial phone audit evidence and generated-image cache unchanged. Exact30-path scope: package27+INDEX+current-state+daily. Contenta611dbf and production-record0dd63da pushed normally to existing origin/master; independent actual remote, localHEAD and tracking all match 0dd63dadee88d7a35201e086c388976ef89c8a53 before this publication metadata. Full packageQA,24 local/staged/committed hashes, all27 package-file byte comparisons, four exact1024x1536 PNGs/pixel pairs and whitespace passed. No dependencies, credentials/config, artwork or public-copy changes. Weekly2026-W44 ledger remains once; historical browser-export latency unresolved. Completed,published on GitHub; no X post/reply/account action.


## 2026-10-31T11:59:51+09:00 — Common Hoopoe Quality Run completed

Completed2026-10-31-common-hoopoe / ヤツガシラ / Upupa epops, Birds/Europe Mediterranean short-grass woodland, local-ready. Slate Sandbox Tree/nocturnal dung beetle; recent-eight/twenty and full-history aliases checked, recent egg-symbiosis repetition weighed against maternal shell-coating mechanism and terrestrial-bird silhouette. Yesterday candidate-only official-scope blocker advanced: live IUCN T22682655A181836360 directly rendered GlobalLC ver3.1, assessed14August2020/published2020; field transcription saved. ITIS/Japanese park names, two real RSPB photos, Naturalis and2014 primary experiment/UGR verified. Cards bacterial egg oil/soil probing/folding crest; main shell-colour change, story blind shell pits/access experiment. Both initial built-in luminous watercolor posters accepted, zero retries; Japanese immediate/full/342x513 phone acceptance before English, same English review. Five diagnostic features/natural occlusion,9 strings/3 numbered illustrated cards,4 exact1024x1536 PNGs/pixel pairs,8 offline sidecars/README links/full packageQA passed. Microscopic oil/bacteria qualitative; no material blocker/human-adoption claim. Actual prompts image-prompt-ja.md/image-prompt-en.md. Weekly2026-W44 ledger re-read exactly once, reused without duplicate reflection or invented reactions.

Daily Quality Loop
- issue: none; both first-pass posters accepted
- priority: clean completion
- tags: #first-pass-visual #watercolor #local-ready
- cause: real-reference form and female/season-specific egg claims locked before art
- next_action: completed visual/editorial/package gates and preserved local-ready state
- tomorrow_change: none; no additional gate or policy

Unresolved carryover: historical browser downloadMedia1809.58s/pageAssets1535.105s latency. Observed RSPB same-page direct-media timeout35 succeeded3.606/2.941s after initial sandboxDNS0.109s; first usable two-photo bundle reused, UGR legacy image unavailable and no usable-image claim. No media export/benchmark/duplicate success or latency-fix claim. No dependency install, Git mutation, GitHub or X publication/account action.


## 2026-10-31T21:22:27+09:00 — Common Hoopoe authorized GitHub closeout
At 2026-10-31T21:22:27+09:00, the user requested today's usual Git closeout in the active voice conversation. Exact28-path scope: package25 plus INDEX/current-state/daily. Existing origin/master and base7bcccdb verified read-only. Full packageQA, four1024x1536 PNGs/pixel pairs, eight sidecars and all25 local/staged/committed package-file hashes passed. Scoped text line endings normalized toLF without logical-copy or binary changes. Content63ee02e and production-record3450f91 pushed normally; actual remote refs/heads/master independently matched localHEAD/tracking3450f91 before this publication metadata. Completed,published on GitHub. No artwork/public-copy changes, dependency installs, credential/config changes, rejected-image cleanup or X account/post/reply action. Weekly2026-W44 remains complete once; historical export latency unresolved.


## 2026-11-01T21:19:54+09:00 — Diving Bell Spider Quality Run completed

Completed2026-11-01-diving-bell-spider / ミズグモ / Argyroneta aquatica, Other invertebrates/Eurasian vegetated freshwater pond including Japan, completed, local-ready. Slate Great Diving Beetle/Giant Sequoia; latest-eight/twenty and full-history historical/bilingual aliases checked. Direct official GlobalNT A3c ver3.1 T85737177A213955433 assessed3April2023/published2026 supersedes zoo's stale unassessed line; current WSC Argyronetidae noted versus older IUCN family. Two real zoo references and2013 bell figure, primary2011 oxygen experiment support cards oxygen uptake/air on hairs/silk room. Main adds resting-demand measurement, story nitrogen loss/shrinkage/refill. Both first-pass built-in deep teal gouache/pencil posters accepted, zero retries, Japanese immediate/full/342x513 phone gate before English. Five defining features/natural far-leg overlap, nine strings, three numbered illustrations, four1024x1536 PNGs/pixel pairs, eight offline sidecars/README links/full packageQA passed. Gas/magnification schematic; no material blocker/human-adoption claim. Actual prompts image-prompt-ja.md/image-prompt-en.md. Weekly2026-W44 ledger re-read exactly one marker, reused without duplicate reflection or invented reactions.

Daily Quality Loop
- issue: none; both first-pass posters accepted
- priority: clean completion
- tags: #first-pass-visual #gouache #local-ready
- cause: actual identity references, lower bell interface and dated global fields locked before art
- next_action: completed visual/editorial/package gates and preserved local-ready state
- tomorrow_change: none; no additional gate or policy

Unresolved carryover: historical browser media-export latency. Direct-media timeout35s transfers0.827/0.262/0.719s after sandboxDNS0.104s, first usable bundle reused. No export/benchmark/duplicate success or latency-fix claim. No installation, Git staging/commit/push, GitHub or X account/post/reply action.


## 2026-11-01T22:26:59+09:00 — Diving Bell Spider authorized GitHub closeout
At 2026-11-01T22:26:59+09:00, the user requested today's Git closeout in the active voice conversation. Exact29-path scope: package26 plus INDEX/current-state/daily. Existing origin/master and base9ebfa41 verified read-only. Content3e10b8d and production-record8ae3b8a pushed normally; actual remote refs/heads/master independently matched local HEAD/tracking8ae3b8a before this publication metadata. All26 package files matched staged/committed bytes and protected hashes, four1024x1536 PNGs/pixel pairs, eight offline sidecars, all25 README links and full packageQA passed. Scoped text line endings normalized toLF without logical-copy or binary changes. Completed,published on GitHub. The user reports personally posting to X in progress; no completed X publication, language, URL or attached image independently verified. Assistant performed no X post/reply/account action. No artwork/public-copy changes, dependency installation, credential/config changes or rejected-image cleanup. Weekly2026-W44 remains complete once; historical browser-export latency unresolved.

## 2026-11-02 — 日輪玉 evidence hold

- issue: publish-blocker / official global-status search unresolved. Both public IUCN search hosts returned403; indexed absence and national subspecies LC/VU cannot settle the Global footer. Browser Use inventory empty, native Chrome launch approval timed out. Selected topic retained with explicit bilingual drafts; no art or completion claim. Resume this evidence gate before generation; no new policy/checklist. Current Tokyo week2026-W45 has no completed ledger marker; unsuccessful daily run does not consume its review. Historical media-export latency unresolved. Tool-reported1703.3085s combined shell wall time contrasted with about2.1s measured HTTP work; classify as uninterruptible tool/approval overrun, not media-transfer success or latency resolution. Recorded 2026-11-02T22:43:59+09:00.

## 2026-11-03 — 日輪玉 official-evidence hold resumed

- issue: publish-blocker / official global-status search remains unresolved for a second run (www/nrl403). Reused selected package, completed real-photo inspection and current Kew synonym/scope checks; separately accepted L.euniceae prevents conflating SANBI's older national VU record. Existing policy already requires the right evidence; no new gate/checklist. Concrete unblock evidence now specified in README/state: accessible official search under accepted name/synonyms or scoped current assessment/Date Assessed. No art or pre-image/full success claimed. Weekly2026-W45 remains pending, W44 preserved. Direct public reference transfers4.438/1.625/1.640s succeeded; historical browser-media latency unresolved. Recorded 2026-11-03T21:52:54+09:00.

## 2026-11-03 — User-directed cancellation and next topic

User cancelled日輪玉/Lithops aucampiae; no substitute today. Package/INDEX/current-state mark cancelled research archive, not active unfinished work; no automatic resume/reselection/subspecies conversion. For4November Asia/Tokyo select a NEW PLANT species; no permanent quota. Match copy/art/assessment taxon; proposed species/subspecies status substitution withdrawn. Global assessment remains unverified, not proven absent. No art/publication/Git mutation. W45weekly review pending, W44 preserved. Existing automation schedule/model/project/status preserved; live/saved prompts contain the override. User-directed disposition record, not a second daily learning. Recorded 2026-11-03T22:58:54+09:00.


## 2026-11-04T11:02:08+09:00 — Giant Baobab Quality Run
- Package:2026-11-04-giant-baobab, アダンソニア・グランディディエリ / Adansonia grandidieri, Plants, western Madagascar; completed, local-ready. One-run plant instruction fulfilled; cancelled日輪玉 untouched.
- Direct official GlobalEN A4c ver3.1, assessed7July2016/published2016; same species as copy/art. Evidence/Copy Lock/pre-image preceded art. Both initial built-in dusk woodblock posters accepted, zero retries; all five defining features/nine strings/three numbered illustrated explanations, full/342x513 phone review passed. Four1024x1536 PNGs/pixel pairs, eight offline sidecars and packageQA pass. No install, Git mutation, GitHub or X action.
- issue: candidate flower photo conflicted with target-species pedicel/petal description before Copy Lock; priority:evidence identity; tags:#reference-taxon-match #pre-art-exclusion. Excluded uncertain flower imagery and used supported compound-leaf card. Learning: a matching caption alone does not settle image identity; compare the actual structure with the botanical diagnosis. Existing reference gate sufficient; no new policy/checklist.
- Carryover: historical browser media-export latency remains unresolved; direct park photo0.157s after DNS failure, MNHN/IUCN media403, browser no-match export56.745s despite35s requested timeout. First usable park bundle reused; no latency-fix claim.

[weekly-style-review: 2026-W45] completed — Reviewed accepted Japanese posters at equal280x420:2026-10-27-common-flying-dragon,2026-10-28-giant-african-millipede,2026-10-29-spotted-salamander,2026-10-30-bare-nosed-wombat,2026-10-31-common-hoopoe,2026-11-01-diving-bell-spider,2026-11-04-giant-baobab. Species silhouettes and distinctive structures remain clear; illustrated explanations readable when opened, with current Japanese/English342x513 phone pairing checked. Crayon/pastel, paper collage, nocturnal gouache, earthy linocut, watercolor, underwater gouache and dusk woodblock give visible variety suited to each organism. Audience reaction data unavailable; visual assessment only. Next adjustment:none. No new art or backfill.


## 2026-11-04T19:46:56+09:00 — Giant Baobab authorized GitHub closeout
At 2026-11-04T19:46:56+09:00, the user requested today's usual GitHub closeout in active voice. Read-only verification established existing origin ryusuke26/animal-infographic-automation, master and base9100f33. Exact42-path union: Giant Baobab25, cancelled Living Stone archive13, INDEX and three operational documents. No unrelated changes. Content605477a and archive/workflow104edf8 pushed normally; actual remote refs/heads/master independently verified equal localHEAD/tracking104edf8 before this publication metadata. All42 local/staged/committed hashes, four1024x1536 PNGs/pixel pairs, eight offline sidecars and full packageQA passed. One archive text file normalizedCRLF-toLF; no logical-copy or binary changes, protected manifests verified. Giant Baobab completed,published on GitHub; Living Stone remains cancelled research archive, never completed art. No artwork, public copy, dependencies, credentials/config or X account/post/reply changes. Weekly2026-W45 remains completed once; historical browser-media latency unresolved. No PR created.


## 2026-11-06T13:17:36+09:00 — Freshwater Butterflyfish official-evidence hold
- Status:needs review,incomplete, not local-ready. Selected Pantodon buchholzi / バタフライフィッシュ (Fishes, West/Central African freshwater surface); preserve same species for next run. Small slate Atlantic Wolffish/Common Hippopotamus, latest-eight/twenty variation and full-history aliases checked. Cancelled Lithops archive untouched.
- issue:official IUCN body inaccessible. Official indexed fields show GlobalLC assessed5June2019/published2020, but direct species/DOI403 persists; FishBase corroboration not substituted. Footer/CopyLock left unresolved, no art/pre-image/full pass or sidecars. Two real photos viewed; primary research and bilingual drafts saved.
- priority:evidence hold; next_action:inspect official record or matchingPDF, then complete bilingual lock and Japanese-first art. No new policy or daily learning. Existing browser-media-export latency remains unresolved.
- Access: sandboxDNS failures; network-capable references succeeded1.672s/0.734s and reused; official403 in2.344s. IAB initial35.192s timeout/reset, second15.602s attach failure; nativeChrome selection stopped because environment could not determine currentURL confidently. Computer use ended; no bypass/live-rendering claim.
- Weekly2026-W45 completed marker already exists; no duplicate review or completed rotation entry. BundledPython loaded; no installation. Git/GitHub/X untouched.
- Current run time:2026-11-06T13:17:36+09:00.


## 2026-11-06T21:09:06+09:00 — Freshwater Butterflyfish resumed and completed
- Initial same-day official-access hold resolved by user-supplied official10-pageHTML-derivedassessmentPDF and matching screenshot. Read allPDF text and visually checked pages1/2/5: Pantodon buchholzi, GlobalLC v3.1, DateAssessed5June2019, published2020, T183157A135016934;2026generation date retained only as provenance. Files copied byte-identically and hashed. No remaining evidence blocker.
- Completed2026-11-06-freshwater-butterflyfish, Fishes/West-Central African freshwater surface, completed,local-ready. Selected topic preserved, cancelledLithops untouched. Three cards escape jump/surface insect ambush/pectoral-pelvic fin distinction; main jump/glide contrast, story experimental in-air movement result beyondcards.
- Both initial built-inImageGen jade/copper ink-wash/pen posters accepted, zero retries/anchors/localrepair. Japanese immediate/full/342x513phone beforeEnglish; all5traits/9strings/3numbered illustrated explanations checked in each. Actual prompts:image-prompt-ja.md/image-prompt-en.md. Four1024x1536PNGs/pixelpairs,8offline sidecars/READMElinks/evidencehashes/fullpackageQA pass. Natural far-fin/ray overlap, qualitative path; no material blocker/humanadoption claim.
- issue:officialaccess hold resolved; no new daily learning/policy/gate. Historical browser-media-export latency unresolved. Weekly2026-W45 completed marker re-read exactlyonce and reused, no repeat reflection or invented audience data. BundledPython/offlinehelper used, no install. Git/GitHub/X untouched.
- Current run time:2026-11-06T21:09:06+09:00.


## Authorized GitHub closeout — 2026-11-06T21:22:20+09:00
The user requested today's usual Git work in the active voice conversation. Read-only verification established existing origin ryusuke26/animal-infographic-automation, master and base0484078; exact34-path scope: package31 plus INDEX/current-state/daily3. No unrelated changes. Contenta9f1c24baf0559217396827e0bc8c808f7d5c3c6 and production-record8f77e05a84e05761d6a690ca0e73bc56914968b4 committed separately and normally pushed. Actual remote refs/heads/master independently matched localHEAD/tracking8f77e05a84e05761d6a690ca0e73bc56914968b4 with a clean worktree before this publication metadata.
Full packageQA, four1024x1536PNGs/pixel-identical pairs, eight offline sidecars, all28READMElinks and all34local/staged/committed file hashes passed. Thirteen package text files aligned toLF without logical copy changes; a manifest-onlyCRLF serialization difference caught before commit was corrected and byte-verified. SuppliedPDF/screenshot, accepted images, public copy and binary references preserved. Completed,published on GitHub; X not posted/replied/accessed. Weekly2026-W45 remains completed once; historical browsermedia latency unresolved. No dependencies, credentials/config or PR changes. Publication-state metadata is committed separately; final remote/local/tracking verification follows.

## 2026-11-07T21:15:31+09:00 — Weedy Seadragon completed locally
- Completed `2026-11-07-weedy-seadragon`, *Phyllopteryx taeniolatus* / ウィーディー・シードラゴン, Fishes / southern Australian temperate kelp and seagrass habitat; completed,local-ready. Current official IUCN record directly indexed: Global VU A2bc, assessed5July2024/published2025, T17177A263199517. Australian Museum and Fishes of Australia support the three locked claims.
- Candidate slate Sun Bear/Pink Fairy Armadillo did not clear current official-evidence gates; full-history aliases/slug and latest-eight/twenty diversity checked. Immediate fish recurrence was accepted only because the marine macroalgae habitat, sparse syngnathid form and male brood hook are distinct from the freshwater surface fish.
- Japanese-first full-size and342x513 phone review followed by English review: five identity invariants, all9 locked strings, three numbered illustrated explanations and cyanotype/coloured-pencil coherence accepted. Natural far pectoral-fin occlusion retained; no retries or local text repair.
- After the user's plan change removed built-in ImageGen access, a deterministic original local scientific-illustration pair was used and explicitly disclosed in README/sources QA; it is not represented as model-generated art. Both direct and posting PNGs are exact1024x1536 pixel-identical pairs; direct-source gates,8 sidecars and full package QA passed. This provenance is the only material caveat.
- Weekly2026-W45 completion marker was re-read and preserved, not duplicated. Historical browser-media-export latency remains unresolved. No Git staging/commit/push, GitHub or X action, dependencies or configuration changes. Current run time:2026-11-07T21:15:31+09:00.

## 2026-11-12T22:10:00+09:00 — Weedy Seadragon posters replaced with user-run image generation
- Run in Claude Code (not Codex). The user generated the Japanese poster in ChatGPT from the corrected image-prompt-ja.md and the English companion from image-prompt-en.md; both supplied 1024x1536 WebP files were converted to PNG, passed direct-source gates, full-size and 342x513 phone review, Copy Lock match, pixel-identical posting normalization, ALT rewrite, eight sidecars and full package QA.
- Earlier user draft rejected for English title, missing footer and Leafy-Seadragon-like branched lobes/colouring. Deterministic 2026-11-07 art and prompts preserved in superseded-deterministic/. An assistant claim that the tail is not prehensile was checked against Fishes of Australia and withdrawn.
- issue: when the user's tool generates the art, put sparse-flap shape and source colour explicitly in the prompt; a generic species name drifted toward the Leafy Seadragon silhouette. No policy change. Pillow installed once into the user's system Python because Codex's bundled Python is not reachable from Claude Code. No Git/GitHub/X action.

## 2026-11-13T15:00:00+09:00 — Wallace's Giant Bee completed (Claude Code, user-run ChatGPT posters)
- Completed 2026-11-13-wallaces-giant-bee, Insects, North Moluccas; completed, local-ready. Official IUCN VU D2 (assessed 2013) read directly in the built-in browser after WebFetch 403.
- issue: quality-drift #layout-overcrowded/#species-identity-drift — the inherited prompt wording "three numbered cards in the lower third" produced an equal boxed row and painted look; English then drew two abdominal stripes. Fixed within the one retry per language by requesting different-sized figures, medium by negation and an explicit single band. next_action: watch; tomorrow_change: write layout as varied figures and state marking counts in every ChatGPT prompt.

[weekly-style-review: 2026-W46] completed — Reviewed accepted Japanese posters at equal 280x420: 2026-10-30-bare-nosed-wombat, 2026-10-31-common-hoopoe, 2026-11-01-diving-bell-spider, 2026-11-04-giant-baobab, 2026-11-06-freshwater-butterflyfish, 2026-11-07-weedy-seadragon, 2026-11-13-wallaces-giant-bee. Species silhouettes remain clear and media still vary (linocut, gouache, watercolour, ink, engraving). The two ChatGPT-era posters have smaller cartouche titles and the smallest explanation type of the seven, so they read weaker at thumbnail size than the earlier bold-title posters; the bee's varied figure layout is closer to the earlier torn-paper cards than the Weedy Seadragon's boxed row. Reaction data unavailable; visual assessment only. Next adjustment: ask ChatGPT for a larger title and larger explanation type.

## 2026-11-14T23:30:00+09:00 — Gharial completed (Claude Code, user-run ChatGPT posters)
- Completed 2026-11-14-gharial, Reptiles (first crocodilian), northern India/Nepal rivers; completed, local-ready. Official IUCN CR A2bce (assessed 30 Dec 2017) read directly in the built-in browser, resolving the candidate's earlier date blocker.
- issue: species-identity-drift — ChatGPT drew the male ghara as two separate smooth balls although the prompt said "ONE rounded, lumpy knob ... like a small round clay pot"; the pot comparison likely invited a clean sphere. Fixed in the one Japanese retry as a targeted edit ("one continuous warty skin bulb joined to the snout, NOT two balls"); English first attempt kept it. A second output of the edit redrew the poster as equal stacked boxes and was rejected. next_action: watch; tomorrow_change: describe soft-tissue structures by texture and attachment, not by an object simile.

## 2026-11-15 — Caterpillar Fungus (Claude Code, user-run ChatGPT)
- issue: none — both posters accepted on the first attempt; explicit "ONE stalk joined to the top of the head, NOT a capped mushroom, NOT Cordyceps militaris" plus figure shapes (medallion / tall oval / frameless) held identity and avoided the equal boxed row. Minor: title katakana spacing uneven, not repaired.
  priority: none; tags: none; next_action: ignore; tomorrow_change: keep naming the nearest lookalike and the figure frame shapes in prompts.

## 2026-11-18 — Wood Frog (Claude Code, user-run ChatGPT)

[weekly-style-review: 2026-W47] completed — Reviewed accepted Japanese posters at equal 280x420: 2026-11-04-giant-baobab, 2026-11-06-freshwater-butterflyfish, 2026-11-07-weedy-seadragon, 2026-11-13-wallaces-giant-bee, 2026-11-14-gharial, 2026-11-15-caterpillar-fungus, 2026-11-18-wood-frog. Silhouettes and defining structures stay clear; media vary (dusk painting, watercolour, engraving, Company School, lithograph wall chart, cut-paper collage). The W46 large-title request shows in Gharial and Wood Frog (bold titles readable at thumbnail); Caterpillar Fungus title remains smaller, and explanation type is still the smallest element on all ChatGPT-era posters. Reaction data unavailable; visual assessment only. Next adjustment: none (keep the W46 large-type request).

- Daily: issue: none. Both ChatGPT posters accepted on first attempt; explicit marking counts plus "no equal boxes, not in a row" again held. Conflicting frozen-water percentages were kept off the poster.

## 2026-11-20 — Narwhal (Claude Code, user-run ChatGPT)

- Daily: issue: an internal-structure diagram (top view of two upper-jaw teeth) came back with a central tusk plus two stubs although the prompt said "exactly TWO teeth"; the retry fixed it after stating the total, the side and "nothing in the centre". ChatGPT regenerated the whole poster instead of a local edit, so all features were rechecked. No policy change. Weekly 2026-W47 already completed (not repeated).

## 2026-11-23 — Common Potoo (Claude Code, user-run ChatGPT)

[weekly-style-review: 2026-W48] completed — Reviewed accepted Japanese posters at equal 280x420: 2026-11-07-weedy-seadragon, 2026-11-13-wallaces-giant-bee, 2026-11-14-gharial, 2026-11-15-caterpillar-fungus, 2026-11-18-wood-frog, 2026-11-20-narwhal, 2026-11-23-common-potoo. Every hero remains identifiable at thumbnail size; media run from watercolour, engraving, Company School and wall chart to collage, woodblock and a toned-paper drawing, so the muted potoo poster contrasts well with the saturated narwhal and wood frog. Large titles hold from Gharial onward; explanation type is still the smallest element, readable at phone size but not at thumbnail. Reaction data unavailable; visual assessment only. Next adjustment: none (keep the W46 large-type request).

- Daily: issue: none. Both ChatGPT posters accepted on the first attempt. Named relaxed→freeze pair, eyelid close-up and "exactly ONE egg, NO nest" figures all held; figure 2 drew one narrow slit rather than separate eyelid notches (depiction caveat, not a contradiction). Commons Special:FilePath returns an error page when the requested width exceeds the original; use a width at or below the original.

## 2026-12-09 — Firefly Squid (Claude Code, user-run ChatGPT)

[weekly-style-review: 2026-W50] completed — Reviewed accepted Japanese posters at equal 280x420: 2026-11-13-wallaces-giant-bee, 2026-11-14-gharial, 2026-11-15-caterpillar-fungus, 2026-11-18-wood-frog, 2026-11-20-narwhal, 2026-11-23-common-potoo, 2026-12-01-firefly-squid. Every hero is identifiable at thumbnail size; the firefly squid is the first dark night-sea ground in the run, so its blue photophores read strongly and it contrasts well with the pale engraving, wall-chart and toned-paper sheets. Titles stay large; explanation type remains the smallest element (readable at phone size, not at thumbnail). Reaction data unavailable; visual assessment only. Next adjustment: none (keep the W46 large-type request).

- Daily: issue: Japanese attempt 1 drew the figure-2 underside view with the lit arms growing from the rear of the mantle and no fins; a same-chat figure-2-only fix request (all arms from the head, fins at the rear) was accepted with text unchanged. English first attempt accepted.


## 2026-12-16T12:30:11+09:00 — Cork Oak finish

[weekly-style-review: 2026-W51] completed — Compared accepted Japanese posters at equal 280x420: 2026-11-14-gharial, 2026-11-15-caterpillar-fungus, 2026-11-18-wood-frog, 2026-11-20-narwhal, 2026-11-23-common-potoo, 2026-12-01-firefly-squid, 2026-12-16-cork-oak. Current English pair also reviewed full/phone. Diagnostic silhouettes remain distinct, illustrated explanations are connected to their subjects; current larger type reads more readily than some older compact captions. Engraved/gouache, lithograph, collage, woodblock and charcoal treatments give variety; bright ochre cork linocut adds a clear bark texture treatment. No measured reaction data available; visual assessment only. Next adjustment: none, retain large title/explanation request.

Daily package completed, local-ready; no retries, no new daily rule. Historical browser media-export latency remains unresolved. No Git/GitHub/X mutation.

## 2026-12-19T21:45:04.7236128+09:00 — Capybara evidence hold

Selected Hydrochoerus hydrochaeris after varied capybara/sunfish/loon slate, latest-eight/twenty scan and full-history alias exclusion. Species-specific communal nursing and waterline morphology supported by ADW/Tokyo Zoo. Official IUCN date/current fields remain unreadable: web retrieval errors, unavailable browser (empty inventory), sandbox DNS failure followed by one permitted direct HTTP403 response; focused PDF search found citations only. Preserved research in 2026-12-19-capybara as needs review, with no inferred footer, Copy Lock, prompts, art or posting sets. Next run resumes the same species and checks official evidence first. No new daily learning/rule. W51 ledger already completed and preserved, no repeat reflection. Historical browser media-export latency unresolved. No Git/GitHub/X mutation; existing Cork Oak changes preserved.


## 2026-12-24T11:35:32.980685+09:00 — Capybara evidence hold rechecked
Resumed 2026-12-19-capybara; official page/PDF/DOI unavailable through web, no connected browser, permitted direct request HTTP403 after sandbox DNS failure. Secondary date lead not substituted for official Date Assessed. Evidence Lock unresolved; no Copy Lock/art/posts/QA pass claimed. Same species retained, no new daily rule. W52 reflection awaits a successful daily package, W51 ledger preserved; historical export-latency carryover unresolved. Existing Cork Oak and pre-existing files preserved. No Git/GitHub/X action.


## 2026-12-26T12:35:27.453276+09:00 — Capybara official evidence hold rechecked
Resumed 2026-12-19-capybara without substitution. Official IUCN canonical species page, /en route, matching PDF route and DOI failed via web retrieval; focused searches returned secondary citations only. Browser inventory was empty and iab unavailable. Direct sandbox request failed DNS; one permitted network retry returned HTTP 403 (Forbidden). No automatic-approval rejection. Current category, global scope and Date Assessed remain unverified. Evidence Lock remains unresolved; no art/posting sets or validation pass. W52 review remains pending first successful completion; W51 marker and historical export-latency carryover preserved. No new daily rule and no Git mutation/GitHub/X action.


## 2026-12-26T12:45:49.834745+09:00 — Capybara official-access hold resolved
User-provided official assessment PDF physical pp1-2 and website screenshot agree: Global LC ver3.1, assessed 1 March 2016, published 2016, T10300A22190005. Preserved artifacts byte-identically. PDF generation/access/print dates are not the assessment date; secondary February lead superseded. Updated README/sources-qa/INDEX/state. Visual Evidence Lock/Copy Lock and art remain pending; no completion, weekly-review marker, Git mutation or publication.


## 2026-12-26T12:55:33.837607+09:00 — Capybara completed, local-ready
User-provided official IUCN evidence unlocked the Capybara package. Inspected three roles for visual identity, locked shared nursing / waterline / toe webbing and accepted both direct gouache posters at full size and 342x513 after sequential review. Both pairs 1024x1536 and pixel-identical, eight sidecars synchronized, full package QA passed. No Git/GitHub/X action.

[weekly-style-review: 2026-W52] completed — Reviewed comparable 270x405 Japanese posters: 2026-11-15-caterpillar-fungus, 2026-11-18-wood-frog, 2026-11-20-narwhal, 2026-11-23-common-potoo, 2026-12-01-firefly-squid, 2026-12-16-cork-oak, 2026-12-19-capybara. Distinct shapes carry across lithograph, collage, woodblock, chalk, linocut and gouache. Some older detailed captions are tight at this size; the current large three bands make the nursing, waterline and foot easy to track. Current English checked for matching composition and readability. No measured reaction data. Next adjustment: none; retain existing large explanation guidance.


## 2026-12-27 — West African Lungfish completed, local-ready
- Resumed the active 2026-12-26 package; no new topic selected. Rechecked FishBase and archived/inspected two real identity photos. Direct sandbox DNS failed; one permitted direct transfer saved both files in about 12 seconds. Historical browser media-export latency stays unverified.
- Oil-impasto Japanese poster first, then paired English. Japanese needed one targeted edit and a policy-authorized local correction of one retained wrong glyph (蘭 -> 繭), bounded to a 29x28 rectangle; rechecked all defining features and nine strings. English first attempt accepted. Both direct-source gates, full/phone visual reviews, normalized pixel correspondence, eight sidecars and full package QA passed.
- Weekly 2026-W52 completed marker rechecked and reused; no duplicate review. One daily learning: for a single localized generated glyph defect retained after the allowed retry, the existing text-safe repair permission can preserve accepted integrated artwork; disclose the exact changed bounds. No new rule added. No Git mutation, GitHub or X publication.
- Closeout time: 2026-12-27T20:51:04.092782+09:00. Gallery rebuild after the completed INDEX entry exited zero and verified both languages: 203 bilingual entries / 406 posters.


## 2026-12-28T21:43:14.726101+09:00 — White-throated Dipper evidence hold

Selected 2026-12-28-white-throated-dipper / ムナジロカワガラス / Cinclus cinclus (Birds, Europe fast rocky streams) after latest-eight/twenty and full-history synonym/bilingual checks; slate Common Musk Turtle and Atlas Moth, completed Hoopoe/Archerfish excluded. BTO/RSPB/Eden support identity, wing-assisted underwater foraging, unwebbed feet and waterside nest-site research. Two exact-taxon adult photos inspected and source pages/hash manifest saved; direct bundle 2.86 seconds, no browser export. Official IUCN page and legacy PDF route returned403 after one permitted network retry; secondary2018 citation/date not used as official Date Assessed. Evidence Lock unresolved, no Copy Lock/prompts/art/posting sets/sidecars/validator pass; incomplete needs review, resume same topic. CUA found no browsers; native Chrome launch for evidence rejected with `Computer Use was not approved to use Google Chrome`; authorized in-app X route unavailable, no account/duplicate/submission check or send. Gallery preflight exited0,203 bilingual entries/406 posters, incomplete entry excluded; no completion rebuild needed. W53 not consumed; W52 completed marker retained. Bundled runtime26.1221.11919, no install; Git/GitHub/X unchanged. No new daily learning or policy gate; historical browser-export latency unresolved.


## 2026-12-28T22:34:32.983971+09:00 — White-throated Dipper completed, local-ready

Resumed same species after user-requested in-app access: current official GlobalLC/ver3.1/DateAssessed9August2018/published2018/T22708156A131946814 directly inspected, resolving initial evidence hold. Two real reference photos reused; EvidenceLock/bilingualcards-v2CopyLock/pre-imageQA before Japanese-first coloured-aquatint art. Japanese sole targeted footer retry retained punctuation-spacing drift; localized typography repair in rectangle(150,1468)-(880,1521) preserves all outside pixels/anatomy/layout; original and unmodified retry local. English initial accepted. All5traits/9strings/three numbered illustrated explanations, full/342x513phone, four1024x1536pixelpairs/eightsidecars/fullpackageQA pass. User requested X then scoped Git/GitHub closeout; account@Ryukkeai verified, no send yet. Existing unrelated drafts and local evidence protected. One daily learning: restored in-app browsing resolved an HTTP403 evidence hold without changing the species or inferring an assessment date. No new policy gate or dependency. Historical browser-export latency still unverified.

[weekly-style-review: 2026-W53] completed — Reviewed accepted Japanese posters at equal280x420:2026-11-20-narwhal,2026-11-23-common-potoo,2026-12-01-firefly-squid,2026-12-16-cork-oak,2026-12-19-capybara,2026-12-26-west-african-lungfish,2026-12-28-white-throated-dipper, plus current English/phone pair. Species silhouettes and defining marks remain clear; current explanations are readable with complete sentences, whereas older tiny explanation type benefits opening the full poster. Marine blue woodblock, toned-paper drawing, ochre linocut, green gouache, earthy oil and cool etched aquatint give visible variety even with several water settings. Audience reaction data unavailable; visual assessment only. Next adjustment:none. No backfill or extra art.

2026-12-28T22:45:57.611820+09:00 Dipper gallery required-package rebuild exited0,204bilingual entries/408posters, bothlanguage thumbnails verified. Authorized in-app X publication completed Japanese first, English separate: JA main2137543930585776257/story2137544259683446998; ENmain2137545152562712989/story2137545427935473893. Each language main+one story only, correctPNG/fullALT/caption, allpubliclyverified; duplicate profile/search/localchecks, no source/backfill/uncertainresend. Browser visibility enabled on userrequest. Scoped Git/GitHub closeout follows.

2026-12-28T22:54:54.378004+09:00 Authorized Git closeout: exact21-file package/INDEX commitf872768 and exact6-file gallery/records commit4550590 created after public X verification. Staged public guard/links/bytes passed;204galleryentries/all816original+thumbnailuses resolve. One normalpush is waiting in native Git Credential Manager Select an account; remote last verified87fbd00, so not marked GitHubpublished. Existingpushsession48459 must be resumed after userselection; no duplicatepush. No privateevidence/references/diagnostics/retryprompt or olderdraft staged.

2026-12-28T22:56:02.419469+09:00 Git authentication/account-selection wait resolved; existingpushsession48459 completedexit0, normal87fbd00..4550590 update. Actualremote refs/heads/master independentlyverified4550590e63ad5938f913ac2e904991336d2f25f3, matchinglocalHEAD. README/INDEX/currentstate/sourceQA now markcompleted,published; thismetadata follows as a separatecommit. No secondconcurrentpush or force; acceptedart/copy/sidecars/privateevidence and unrelateddrafts preserved.


## 2026-12-29T22:52:17.342986+09:00 — Platypus daily package local-ready
- Bothinitialgouachepostersaccepted, no retry/repair; sourcegates/fullsize+phone/identity/text/medium/3illustratedexplanations and completepackageQA passed. OfficialGlobalNT assessed2014/published2016; Need updating retained, no invented2026assessment. Source acquisition6.73seconds, originalHTMLzip and2photoslocalonly. Gallery required-packagebuild exited0,205bilingualentries/410posters andboththumbnailsverified. W53singleexistingcompletion reused. X pending standingauthorization, Git/GitHub untouched.
- Daily learning: a send click without a visible confirmation or verified publicURL is an uncertain submission; preserve it and stop dependent language posts. @Ryukkeai/profile+exacttaxon duplicates checked, Japanesecaption/onePNG/fullALT verified. One send only, composer unchanged, independentprofile reload no newpost. No resend, story or English. Local package remainscomplete. Historical browser-export latency remains unresolved; no new gate.

X final verification recorded 2026-12-29T22:57:20.887950+09:00; no publicURLs verified.


## 2026-12-29T23:40:27.889437+09:00 — Platypus X hold resolved; GitHub closeout authorized
- Japanese/English eachmain+oneexactstory publiclyverified, singlecorrectPNG/fullALT. FourURLs inREADME/memory; profile506to510 and4newposts beforedipper, no duplicateobserved. InitialJAunconfirmedthenauto-reviewblockedretry; explicituser permission acceptingduplicaterisk preceded successfulaccessibilitysend. No deletion/source/backfill. GitHubpublication separatelyrequested afterX; scopedcloseoutpending.
- Existingdailyissue resolved: silentDOMclicks didnotprovepublication; actualaccessibilitysend producedobservablesuccess andpublicURLs. No newgate/weeklyreview/art/copychange.


## 2026-12-30T00:04:57.010047+09:00 — Platypus authorized GitHub content published
- Packagef3b8eea/gallery-records09ec8f6 normallypushed, actualremote/localHEAD verified09ec8f687d1b2ca2ead52508129002a0c8dc17cf. Gallery205bilingualentries/410posters, all820original/thumbnailuses andcataloglinksresolveintheGittree. Privateevidence/photos/diagnostics/unrelatedolderdraftsexcluded. X4verifiedURLs preserved. No art/copychange/newweeklyreview/PR/forcepush/configcredentialchange. Finalpublicationmetadata follows.
- GCMaccountselection waitresolved; nativeinspectiontoolcall overran1234.81seconds thenexpired. Pushcompletedmeanwhile; collectedoriginalsuccess, norepeatedpush. No hardtimeoutclaimed.


## 2026-12-30T10:23:42.338558+09:00 — Giant Sequoia Quality Run
- Completed `2026-12-30-giant-sequoia`, Plants/North America; bothinitialwoodcuts accepted,0retries,allvisual/packageQA passed; completedlocal-ready. W53completedmarker rechecked/reused. Galleryrequired-package next; Xstandingauthorization afteraccount/duplicatecheck. NoGitmutation.
- issue: browserphotoexport ignored timeout expectations and expired after329.77s, no file path; priority:referenceaccess; cause:uninterruptible media transfer, not a proven missing species reference; next_action: stoppedtransferroute, used real on-page trunk/cone photographs and exact-taxon descriptions with localtranscription; tomorrow_change: prefer an already usable local file or observed direct media route, do not claim timeout enforcement. No policychange.

Closeout 2026-12-30T10:30:43.714945+09:00: gallery required-package exit0,206bilingualentries/412posters. All4GiantSequoiaXposts verified;JAfirst/onePNGfullALT/main+one storyeach,profile510to514/no duplicateobserved/noresend. URLs inREADME. Art/copyhashes unchanged;Git/GitHubuntouched.

GitHub closeout authorized 2026-12-30T10:40:53.314983+09:00: user requested publication in voice after X completion; current GiantSequoia publicpackage/gallery/scopedrecords only, contentpush pending. Artwork/copy unchanged; evidence/diagnostics/olderdrafts staylocal.

2026-12-30T10:43:04.866096+09:00 — GitHub content commitd1c3277 prepared with27scopedfiles,all824galleryuses/indexlinks checked,4arthashesunchanged. ONE normalpush26792 waits at observed GCM Select an account; no successyet, noduplicatepush/nativegetAppinspection. User account selection required.

2026-12-30T10:57:23.325193+09:00 — GiantSequoia GitHub contentpublished: originalpush26792 completedexit0, contentd1c3277c220746d8b639083c2cb81765bb5033f4, actualremoteindependentlymatcheslocalHEAD beforepublishedmetadata. Accountselectionwaitresolved; mechanismnotinferred. All824galleryuses/206entries/412posters and4arthashes verified;27scopedfiles. No privateevidence/diagnostics/olderdrafts, force/configcredentialchanges orXresend.

## 2026-12-31T18:37:26.807026+09:00 — American Burying Beetle Quality Run completed

Completed2026-12-31-american-burying-beetle,Insects/NorthAmerican meadowsoil,completedlocal-ready/Xpublished. Latest8/20 andfullhistoryaliases foundcandidate-onlyOctober26; officiallatestGlobalVU A3ce ver3.1 assessed2December2025/published2026,T14760A21425637 directlyread; oldCRsuperseded. TwoMDCrealphotos/USFWS/ITIS lockparentalfeeding,burial,pronotalpatch; mainaddsadjacenteggs,storyfoodpreparation/secretions. Transparentkatakanatitle,nostandardJAPnameclaim. Bothinitialgouache/pencilpostersaccepted,zeroretries/repairs,5features/9strings/3illustratedexplanations/full+342x513phone/four1024x1536pixelpairs/8sidecars/fullpackageQA pass. Galleryexit0/bothlanguagesverified,207entries/414posters. W53completedmarker recheckedexactlyonce/reused. Xall4postsverified Japanese thenEnglish main+onestoryeach,matchingPNG/fullALT,bothmains1reply,no duplicateobserved/uncertainsend; URLsREADME+automationmemory. NoGit/GitHubmutation. NativeChromelaunchoverran19866.1134seconds/expired,notrepeated; built-inbrowser availableafterusersteering,allworkcompleted. Historicalmediaexportlatencyunresolved;directphototransfers0.664seconds.

Daily Quality Loop
- issue: searchable old IUCN CR assessment was superseded by a current official VU record.
  priority: evidence-quality
  tags: #latest-assessment-link #global-scope #completed-X
  cause: search indexing and the old species URL remained accessible after reassessment.
  next_action: followed the official latest Global link and locked the field-level assessment date before art.
  tomorrow_change: follow a not-latest warning to the current Global assessment before Copy Lock.

## 2026-12-31T19:05:41.725967+09:00 — American Burying Beetle GitHub closeout

Userauthorizedcontent074e7ec4693863a40a116ef81bdbc5df1a3c1353 normallypushed toorigin/master; actualremote independentlyequalbeforepublished-state update. RevalidatedfullpackageQA,publicationguard,whitespace,20publicpackagefiles/2thumbs/5records,all828galleryimageuses/navigation and4unchangedarthashes. Privateevidence/references/diagnostics andunrelatedolderdrafts staylocal. Existingpushcompletedexit0; commit-shell sandboxfailure resolved byapprovednormalretry withhookpreserved; no credential/configuration/forcechanges ornewXaction. Published-state metadata records this verified closeout.


## 2027-01-01T21:57:30.643430+09:00 — Ocean Sunfish local-ready
Selected familiar Mola mola with unfamiliar paired-fin propulsion after latest8/20/full-history checks; priorofficial-date blocker advanced by directGlobal2011VU fieldread. Saturatedblue copperplate/aquatint pair bothinitialaccepted, zero retry/repair; fullidentity/text/phone/packageQA and8sidecars pass. Existing2026-W53marker reused. INDEX completedentry saved; galleryrequired build next, Xstandingauthorization pending livechecks; no Git/GitHub mutation. Daily learning: currentexact-taxon adultdiagnostics allow useful familiar-animal anatomy without repeating pooled recordmass/egg/rewarming claims. Twoobserved directreferenceURLs downloaded4.939seconds aftersandboxDNSfailure, noexportretry; historicallatency unresolved.

2027-01-01T22:01:36.763838+09:00 closeout: requiredgalleryexit0, verified208bilingualentries/416posters/bothnewthumbnails. FullpackageQApass; storedXauthorizationnotacceptedbyautomaticreview forcurrentexactsubmission,sendblockedbeforeexecution. JAdraftcaption/PNG/fullALTretained, no retry/workaround/story/English. Needexplicitcurrentuserapproval; noGit/GitHubmutation.

2027-01-01T23:20:07.713961+09:00 — Ocean Sunfish X closeout: JAandENmain+onestoryeachallpublicverified,matchingPNG/fullALT,profile518to522/no duplicateobserved. Englishresendonlyafterexplicituserduplicateriskpermission; no deletion/source/backfill. GitHubnowuserauthorizedafterX; scopedreleasependingverification. Fouracceptedarthashesunchanged.

2027-01-01T23:22:44.434191+09:00 — Ocean Sunfish GitHubcontentpublished: normalpushcompleted,actualremote independentlyequals606efb5173a1402bc57f80142b2217006ee6ae2c. Public20packagefiles/2thumbs/5records,208bilingualgalleryentries/416posters/all832original-thumbnailuses/navigation verifiedagainstGitindex,4arthashesunchanged. Privateevidence/references/diagnostics/olderdraftsexcluded. Xallfouruntouched. Finalpublishedmetadata commit/push/verification next. Currentrun time:2027-01-01T23:22:44.434191+09:00.

## 2027-01-02 — Shaggy Mane completed local-ready
Completed2027-01-02-shaggy-mane/Coprinus comatus/ササクレヒトヨタケ,Fungi and lichens,TemperateNorthernHemisphere-Global lawn. Latest8/20/fullhistoryaliases and variedjellyfish/roadrunnerslate checked. One ink-wash/white-gouache mossgreen pair, bothinitialaccepted,zero retries/repairs;5diagnosticfeatures/9strings/3numbered illustrated explanations/full+342x513phone/4exact1024x1536PNGpixelpairs/8offline sidecars/fullpackageQA pass. Actualprompts image-prompt-ja.md/image-prompt-en.md;3realreferencephotos/evidence staylocal. Tokyo2026-W53 completedledger rechecked exactlyonce/reused. X current browserinventoryempty/no submission; required-packagegallery follows savedINDEXcompletion. NoGit/GitHubmutation.
- issue: IUCN primary page/PDF returned403 while the specialist site's published reproduction exposed exact taxon, category and assessment-date fields.
- priority: fact-risk
- tags: #official-partner-evidence #assessment-date #disclosed-access
- cause: primary access unavailable in web/directHTTP and no live in-app browser exposed.
- next_action: preserved exact specialistHTML with date26February2018/GlobalLC/recordID, separated2019publication/2022errata, and disclosed the route in both publicsource blocks.
- tomorrow_change: preserve field-level date evidence and route disclosure when a published specialist reproduction is used; do not substitute publicationyear or infer unassessedstatus.
Finished localQA: 2027-01-02T19:45:03.1888282+09:00. Gallery/publication final outcome follows.

Final outcome 2027-01-02T19:46:20.8260316+09:00 : required-packagegallery exit0/209bilingualentries418posters/newJA+ENentry andboththumbnails verified. Final reinitializedCUA explicitly Browser is not available: iab; no account/duplicatecheck orpublicsendattempt, no uncertainsubmission/publicURL; Xblocked, localready. NoGit/GitHubmutation. Standingauthorizationretained; laterdailynewtopic/noautomaticbackfill.

## 2027-01-02T20:52:59.782565+09:00 — Shaggy Mane user-requested evidence and publication closeout
Direct official IUCN currentGlobalLC/ver3.1,assessed26February2018/published2019/errata2022 verified in newlyavailable in-appbrowser; earlierpartneraccesscaveat retired,sourceblocks/2sidecars updated,fullpackageQA passed,4acceptedartfilesunchanged. UserauthorizedXthenGitHub. All4XpostsverifiedJapanese first thenEnglishmain+onestoryeach,matchingPNG/fullALT360JA935EN,bothreplycounts1,freshprofile522to526/no duplicateobserved/no uncertainpublicsend. URLsREADME+Automationmemory immediately. No newdaily learning orweeklyreflection; W53pointer retained. ScopedGitHub closeout active.

2027-01-02T20:56:01.580103+09:00 — Shaggy Mane GitHub content published: normalpushsession80364completedexit0; actualremote independently equals226bd0e763ce8ad8d36fd82d7ecfb9dd2736b8dc. Public20packagefiles/2thumbs/5records;209bilingualgalleryentries418posters/all836imageuses/navigationGitindexverified,4arthashesunchanged/fullpackageQA/stagedguards/whitespacepassed. Privateevidence/references/diagnostics/olderdraftslocal. Xallfourunchanged; finalpublishedmetadata closeout follows. No newlearning/weeklyreview.
