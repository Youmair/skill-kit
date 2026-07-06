# skill-kit — Map of Content

The design knowledge layer for AI agents.

**24 platforms** · **577 enriched skill files** · **9 categories** · 100% real, licensed content

> This is the curated **v1** set: only folders with fully enriched, source-attributed,
> license-declared content. Stubs, vendor-only annotations, and unverified clones are
> excluded. See [`README.md`](README.md) for the pitch and [`METHODOLOGY.md`](METHODOLOGY.md)
> for how it was built.

Last curated: 2026-07-06

## Sections

- [Skills/](Skills/) — concept-first, de-duplicated skill files (the 9 v1 categories below)
- [Platforms/](Platforms/) — one index per platform / registry / tool
- [_raw-catalogs/](_raw-catalogs/) — re-runnable generator + merge scripts
- [UI-Design-Skills-Tools-Landscape-2026.md](UI-Design-Skills-Tools-Landscape-2026.md) — the original landscape report this brain grew from
- [README.md](README.md) · [METHODOLOGY.md](METHODOLOGY.md) · [LICENSE](LICENSE) · [NOTICE.md](NOTICE.md) · [ATTRIBUTIONS.md](ATTRIBUTIONS.md)

## Categories

| Folder | Files | MIT | CC-BY-SA | Anthropic | What's inside |
|---|---:|---:|---:|---:|---|
| [Skills/styles/](Skills/styles/) | 121 | 119 | 2 | — | glassmorphism, brutalism, neumorphism, liquid-glass… |
| [Skills/palettes/](Skills/palettes/) | 96 | 96 | — | — | 6-color hex tables, CSS vars, Tailwind config |
| [Skills/rules/](Skills/rules/) | 95 | 81 | — | 14 | audit rules, accessibility checks, spacing systems |
| [Skills/typography/](Skills/typography/) | 57 | 57 | — | — | font pairings, Google Fonts URLs, @import snippets |
| [Skills/workflows/](Skills/workflows/) | 105 | 105 | — | — | UX guidelines, design process patterns |
| [Skills/patterns/](Skills/patterns/) | 46 | 17 | 29 | — | landing page patterns, form flows, nav structures |
| [Skills/commands/](Skills/commands/) | 27 | 27 | — | — | agent command templates |
| [Skills/charts/](Skills/charts/) | 25 | 25 | — | — | chart type metadata, when to use what |
| [Skills/components/](Skills/components/) | 5 | — | 5 | — | component-level design specs |
| **TOTAL** | **577** | **527** | **36** | **14** | |

The 36 CC-BY-SA files (all from the designmd.ai community) are tagged `license: CC-BY-SA`
and `composable: false` so they can be filtered out of composed output. See [NOTICE.md](NOTICE.md).

## Platforms (24)

- [aitmpl](Platforms/aitmpl.md)
- [anthropic-frontend-design](Platforms/anthropic-frontend-design.md)
- [bergside-design-md-chrome](Platforms/bergside-design-md-chrome.md)
- [bergside-design-md-figma](Platforms/bergside-design-md-figma.md)
- [bolt-new](Platforms/bolt-new.md)
- [builder-io](Platforms/builder-io.md)
- [design-extractor-chrome](Platforms/design-extractor-chrome.md)
- [designmd-ai](Platforms/designmd-ai.md)
- [explainx-ai-registry](Platforms/explainx-ai-registry.md)
- [figmadesignmd](Platforms/figmadesignmd.md)
- [getdesign-md](Platforms/getdesign-md.md)
- [google-stitch](Platforms/google-stitch.md)
- [layout-design](Platforms/layout-design.md)
- [lovable](Platforms/lovable.md)
- [magic-patterns](Platforms/magic-patterns.md)
- [marie-claire-dean-designer-skills](Platforms/marie-claire-dean-designer-skills.md)
- [meku-dev](Platforms/meku-dev.md)
- [mocha](Platforms/mocha.md)
- [replit-agent](Platforms/replit-agent.md)
- [typeui](Platforms/typeui.md)
- [ui-ux-pro-max-skill](Platforms/ui-ux-pro-max-skill.md)
- [v0-vercel](Platforms/v0-vercel.md)
- [vercel-web-interface-guidelines](Platforms/vercel-web-interface-guidelines.md)
- [voltagent-awesome-design-md](Platforms/voltagent-awesome-design-md.md)

## Where the v1 content comes from

- **TypeUI / bergside/awesome-design-skills** (MIT) — styles
- **MC Dean / Owl-Listener/designer-skills** (MIT) — workflows + commands
- **ui-ux-pro-max-skill** (MIT) — palettes, typography, charts, UX workflows, patterns, styles
- **Vercel labs / web-interface-guidelines** (MIT) — rules
- **Anthropic frontend-design** (Anthropic custom terms) — 14 design-direction rules
- **designmd.ai community** (CC-BY-SA, tagged) — 36 patterns + components

## How to use this brain

1. Pick a skill (e.g. `Skills/styles/glassmorphism.md`) and read it.
2. Frontmatter has `url_sources`, `license`, `fetched_at`, and `status`.
3. Follow `[[wikilink]]` cross-refs to related concepts.
4. Every v1 file is `status: enriched` — full content from a verifiable source.

## Regenerating

The generator + merge scripts live in [_raw-catalogs/](_raw-catalogs/). The v1 categories
are produced by:

- `generate_brain.py` — creates the folder skeleton + stub files
- `merge_styles.py` — three-source merge for Styles
- `merge_workflows.py` — merge for Workflows
- `merge_patterns_components.py` — designmd.ai + ui-ux-pro-max merge for Patterns + Components
- `merge_rest.py` — Rules + Commands + Charts merge
- `final_retry.py` — retry pass for rate-limited designmd.ai entries

Run [`license-sweep.sh`](license-sweep.sh) from the repo root to re-verify the license state
of the v1 set before publishing.
