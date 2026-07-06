# NOTICE — Licensing of skill-kit content

skill-kit is a **collection**. Two layers of licensing apply.

## 1. Original work — MIT

Everything authored by the maintainer is MIT-licensed (see `LICENSE`):
the build scripts, the frontmatter schema, `_MOC.md`, `METHODOLOGY.md`, the
repository structure, and the composer.

## 2. Aggregated skill content — licensed per file

Each file under `Skills/` aggregates content from an upstream open-source
source. **Each file keeps its source license.** The governing license for any
skill file is the value of its frontmatter `license:` field.

```yaml
---
name: glassmorphism
license: MIT          # <- this is the governing license for THIS file
url_sources:
  - https://github.com/bergside/awesome-design-skills/...
---
```

To reuse a file, follow the license in its frontmatter. When in doubt, check
the file. Full source attribution is in `ATTRIBUTIONS.md`.

## 3. ShareAlike (CC-BY-SA) content — read this before composing

Some files carry **CC-BY-SA**. ShareAlike is copyleft: any adaptation that
incorporates a CC-BY-SA file must itself be released under CC-BY-SA, and
CC-BY-SA content cannot be relicensed under MIT.

Practical consequence for the composer: **composer output that merges a
CC-BY-SA source inherits CC-BY-SA.** To keep composed output cleanly
permissive, the composer excludes CC-BY-SA sources by default. CC-BY-SA files
are tagged in frontmatter (`license: CC-BY-SA`) so they can be filtered.

## 4. What is deliberately NOT included

Content from sources that grant no redistribution license is excluded from
this repository. A public repository with no LICENSE file grants no reuse
rights, so such content cannot be lawfully redistributed here regardless of
the upstream author's stated intent.

---

*Not legal advice. This NOTICE describes the maintainer's good-faith
compliance approach for aggregated open content.*
