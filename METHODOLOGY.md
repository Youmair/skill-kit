# METHODOLOGY — how skill-kit was built

skill-kit is 577 enriched design-knowledge files. This document is the honest record
of how they were produced — and, just as importantly, how the raw output was curated
down to something safe to publish.

The method generalizes. If you want to turn a scattered domain into a structured,
queryable knowledge graph, this is the shape of it.

---

## 0. The starting point: one report

It began with a single 17 KB landscape report — [`UI-Design-Skills-Tools-Landscape-2026.md`](UI-Design-Skills-Tools-Landscape-2026.md) —
that surveyed the emerging ecosystem of AI design-skill platforms. A report is not a
knowledge base. It's prose. You can't `grep` it, you can't compose from it, and an agent
can't consume a slice of it. The goal was to turn that prose into atoms.

## 1. Enumerate — 8 parallel research agents

The first move was breadth, not depth. Eight research agents ran in parallel, each
assigned a slice of the ecosystem, and between them they enumerated **24 platforms** —
registries, chrome extensions, design-skill repos, community upload sites. Each agent
returned a raw catalog of what that platform offered.

The lesson: **decompose discovery and fan it out.** One agent reading 24 platforms
serially is slow and drifts. Eight agents reading three each is fast and stays focused.

## 2. Scaffold at scale — one script, 1,148 files, under a second

With the catalogs in hand, a single Python script (`_raw-catalogs/generate_brain.py`)
scaffolded the entire folder skeleton and **1,148 stub files** in under a second — one
file per concept, each with a complete frontmatter block (`name`, `type`, `category`,
`platforms`, `url_sources`, `license`, `status`) and an empty body.

This is the concept-first commitment made physical: when three platforms describe
"glassmorphism," that is *one* file with three sources, not three near-duplicates. Dedup
happens at the concept level, before any content is written.

The lesson: **scaffold the whole structure before you fill any of it.** A thousand honest
empty files with correct metadata beats fifty hand-crafted ones and no system.

## 3. Enrich per category — focused merge scripts

Each category was then filled by a dedicated merge script that pulled real content from
that category's source:

- `merge_styles.py` — three-source merge for Styles
- `merge_workflows.py` — merge for Workflows
- `merge_patterns_components.py` — designmd.ai + ui-ux-pro-max for Patterns and Components
- `merge_rest.py` — Rules, Commands, Charts
- `final_retry.py` — a retry pass for entries that failed the first time

Scripts, not hands. Every file is the output of a repeatable process, which means the
brain can be regenerated as the ecosystem moves. It is re-runnable, not artisanal.

## 4. The audit-first pattern

Each merge followed the same four-beat loop:

**audit → merge → fix → report.**

Before writing, audit what's actually in the source. Merge it in. Fix what didn't map
cleanly. Then report — counts, what enriched, what stayed a stub, what had no source.
The report is not an afterthought; it's the quality gate. You cannot fix what you refuse
to measure, and the report forces the measurement every single pass.

## 5. Rate-limit engineering, not patience

The designmd.ai community content sat behind an aggressively throttled API. The naive
approach — fetch everything, sleep on failure — would have taken hours and still dropped
files. Instead the fetch was engineered around the limit: batch, back off, and run a
dedicated `final_retry.py` pass that swept up only the entries the first pass missed.

The lesson: **when a source fights back, engineer the access pattern.** Patience is not a
strategy; a retry pass keyed to what actually failed is.

## 6. Honest annotation over fake completeness

The raw build produced 1,148 files. Only 959 carried real downloaded content. The other
189 were **honestly marked** — `stub-no-source`, `vendor-only`, or `downloaded` — never
padded with plausible-sounding filler.

A stub that says "no source found" is worth more than 30 KB of scraped marketing copy that
may or may not be real. The `status:` field makes the gaps queryable
(`grep -l "status: stub-no-source"`), which turns honesty into a to-do list instead of a
liability.

## 7. From raw brain to v1 — the curation nobody sees

A raw knowledge dump is not publishable. Turning 1,148 mixed-quality files into a clean
577-file v1 took a second, unglamorous pass — and this is the part most "I built X in 90
minutes" stories quietly skip:

- **A license sweep** (`license-sweep.sh`) audited every file's frontmatter. It surfaced
  214 files with no `license:` field, 100 with vague non-license strings ("varies",
  "see upstream repo"), and 31 carrying sticky CC-BY-SA.
- **Backfill, not guesswork.** 213 of the "missing" files traced to a single MIT source
  (`ui-ux-pro-max`); their license was backfilled from verified provenance, not assumed.
- **Cuts on principle.** Eleven `explainx-*` files were wholesale clones of third-party
  `SKILL.md` files, each from a different repo, none with a verified redistribution right.
  They were cut — including one from a repo with no LICENSE file at all.
- **ShareAlike segregation.** The 36 CC-BY-SA files (all designmd.ai) were tagged
  `license: CC-BY-SA` and `composable: false` so copyleft can never silently contaminate
  composed output.
- **Scope discipline.** Six folders of stubs and vendor-only annotations
  (`industries/`, `templates/`, `presets/`, …) were excluded from the published set.

The result is the number that matters: **577 files, every one enriched, sourced, and
licensed.** Quality bar over coverage.

---

## The generalizable method

Strip away the specifics and the recipe is domain-independent:

1. **Start from a landscape**, not a blank page.
2. **Decide a structure** — atomic, concept-first, with a frontmatter schema.
3. **Enumerate in parallel** — fan out discovery, don't serialize it.
4. **Scaffold at scale** — build every empty file with correct metadata first.
5. **Enrich from sources** with repeatable scripts, audit-first.
6. **Engineer around rate limits** instead of waiting them out.
7. **Refuse to fake completeness** — mark the gaps, they become the roadmap.
8. **Curate before you publish** — license, cut, and scope with discipline.

Take any scattered domain and run it through those eight steps, and you get the same
thing skill-kit is: a structured knowledge graph a machine can actually use.
