# UI Design Skills & Templates for AI Coding Agents
## Landscape Report — May 2026

---

## TL;DR

A new ecosystem has emerged around **DESIGN.md** and **SKILL.md** files — plain markdown documents that tell AI coding agents (Claude Code, Cursor, Codex, Google Stitch) exactly how your UI should look. Google open-sourced the DESIGN.md spec in April 2026 under Apache 2.0, making it a de facto standard. Meanwhile, "vibe design" tools (Stitch, v0, Lovable, Bolt) let non-developers generate full-stack apps from prompts. This report maps every major player, tool, and resource across the space.

---

## 1. The Core Problem These Tools Solve

Every AI coding agent produces the same generic UI: purple-and-white gradient, Inter font, four cards in a grid, identical hover states. Reddit calls it "container soup." The r/ClaudeAI community coined it — "screams I just used one Claude prompt."

The fix is giving the AI a **design system it can read**. That's what DESIGN.md and SKILL.md files do. Drop one in your repo root, and the agent follows it across every session instead of falling back to its default aesthetic.

---

## 2. The Two File Formats

### DESIGN.md
- **What it is:** A markdown file describing your design system in 9 sections — visual theme, colour palette, typography, component styles, layout principles, depth/elevation, do's and don'ts, responsive behaviour, and an agent prompt guide.
- **Origin:** Google Stitch (May 2025), open-sourced April 21, 2026 under Apache 2.0.
- **Purpose:** Human-readable *and* machine-parseable. Declarative — describes *what* the palette is, what the type scale is, what the radius is.
- **Works with:** Claude Code, Cursor, Copilot, Google Stitch, Windsurf, Codex, any LLM that reads markdown.

### SKILL.md
- **What it is:** The agentic counterpart. Describes *how* the agent should use the design system — workflow steps, Do/Don't rules, quality gates, accessibility constraints, WCAG compliance checks.
- **Origin:** Anthropic's Claude Code ecosystem, popularised by TypeUI.
- **Purpose:** Procedural — turns design rules into executable agent instructions.
- **Key difference:** DESIGN.md = documentation. SKILL.md = procedure.

When an agent has both, it applies rules with greater consistency than with either alone.

---

## 3. Platforms & Libraries Offering Design Skills/Templates

### 3.1 designmd.ai (the example you shared)
- **What:** Open library of 454+ documented DESIGN.md files — the largest collection.
- **How it works:** Browse by style (Minimalism, Swiss, Brutalism, Futurism, etc.), download a single .md file, drop it in your repo root.
- **Compatible with:** Claude Code, Cursor, Kiro, Windsurf, Cline, Google Stitch.
- **Format:** YAML front matter with design tokens + markdown prose with rationale and constraints.
- **Setup guides:** Provides specific configuration instructions for Cursor (.cursorrules), Claude (CLAUDE.md reference), Kiro (.kiro/steering), Windsurf (global_rules.md), and Google Stitch (direct export).

### 3.2 TypeUI (typeui.sh)
- **What:** Design skills CLI + curated library of 67 handcrafted SKILL.md files.
- **Creator:** bergside (Romanian developer community, very active on Reddit r/ClaudeAI).
- **How it works:** `npx typeui.sh pull glassmorphism` → drops the SKILL.md into your `.claude/skills/` or `.cursor/skills/` directory.
- **Key features:**
  - CLI tool for generating, updating, and randomising design systems.
  - Each skill is a folder containing SKILL.md (agent instructions) + DESIGN.md (human companion).
  - Styles include: Glassmorphism, Brutalism, Minimal, Cafe, Bento, Bold, Claymorphism, Paper, and 60+ more.
- **Pricing:** Free tier + paid subscription for premium skills.
- **Reddit traction:** The creator's post "I built a list of 48 design skill files for Claude" was one of the top posts in r/ClaudeAI in March 2026.

### 3.3 VoltAgent / awesome-design-md (getdesign.md)
- **What:** Open-source collection of DESIGN.md files extracted from real brand websites (Stripe, Figma, Vercel, Apple, Nike, Airbnb, etc.).
- **GitHub:** VoltAgent/awesome-design-md — MIT License.
- **How it works:** Each file follows Google's DESIGN.md format with extended sections. Drop it in your project root. 69+ files across AI platforms, developer tools, fintech, e-commerce, media, and automotive brands.
- **Bonus:** Includes preview.html and preview-dark.html for each — visual catalogues showing colour swatches, type scale, buttons, and cards.
- **Custom requests:** You can request a DESIGN.md for any specific website at getdesign.md/request, including private requests.
- **Browsable frontend:** getdesign.md

### 3.4 Anthropic's Built-in frontend-design Skill
- **What:** Ships with Claude Code. 277,000+ installs as of March 2026.
- **Key rule:** Explicitly bans Inter, Roboto, Arial, and Space Grotesk to force visual distinctiveness.
- **Limitation:** Reddit's main complaint about Claude Design (launched ~April 2026) was that every output looks the same — teal gradients, serif font, blinking status dot. This is because the built-in skill has a small set of default presets it falls back to with loose prompts.
- **Install:** `claude plugin add anthropic/frontend-design`

### 3.5 Vercel Labs / Web Interface Guidelines Skill
- **What:** Reviews existing UI code against 100+ rules covering accessibility, performance, and UX best practices.
- **GitHub:** vercel-labs/agent-skills — 19,487 stars, MIT License.
- **Focus:** Correctness over aesthetics. Proper ARIA attributes, heading hierarchy, form labels, keyboard navigation, colour contrast.
- **How it differs from Anthropic's skill:** Anthropic = creative direction. Vercel = correctness audit.

### 3.6 Designer Skills Collection (Marie Claire Dean)
- **What:** 63 design skills + 27 commands organised into 8 plugins.
- **Scope:** Research, systems, strategy, UI, interaction design, prototyping/testing, design ops, and everyday toolkit.
- **Key commands:**
  - `/design-research:discover` — full research discovery cycle (personas, empathy map, journey map)
  - `/ui-design:color-palette` — accessible colour system generation
  - `/design-ops:handoff` — developer handoff package with measurements, behaviours, edge cases, QA checklist
  - `/prototyping-testing:evaluate` — heuristic evaluation
- **Philosophy:** "Structure matters more than content. Claude doesn't need paragraphs of theory. It needs clear frameworks, decision criteria, and understanding of when to apply what."
- **Free on GitHub.**

### 3.7 ui-ux-pro-max-skill
- **GitHub:** nextlevelbuilder/ui-ux-pro-max-skill — 77,600 stars (massive).
- **What:** Comprehensive design intelligence skill for building professional UI/UX across multiple platforms.
- **Covers:** 50+ styles, 161 colour palettes, 57 font pairings, 161 product types, 99 UX guidelines, 25 chart types across 10 stacks (React, Next.js, Vue, Svelte, SwiftUI, React Native, Flutter, Tailwind, shadcn/ui, HTML/CSS).
- **Note:** This is already installed in your Claude environment as a user skill.

### 3.8 explainx.ai Skills Registry
- **What:** A marketplace/registry for installable agent skills, including design-md.
- **Install:** `npx skills add https://github.com/whyashthakker/design-md --skill design-md`
- **Focus:** Creating and maintaining DESIGN.md files for consistent UI generation.

### 3.9 aitmpl.com
- **What:** Browse and install pre-built Claude Code skills with a single npx command.
- **Focus:** Broader than design — covers coding templates and configurations.

---

## 4. Extraction Tools (Get DESIGN.md From Existing Sources)

### 4.1 DESIGN.md Generator — Chrome Extension (bergside)
- **Chrome Web Store:** "DESIGN.md Style Extractor - TypeUI"
- **What it does:** Click on any website → extracts colours, typography, spacing, components, shadows, font faces, CSS custom properties → generates DESIGN.md or SKILL.md.
- **Privacy:** No login, no analytics, runs entirely in-browser.
- **GitHub:** bergside/design-md-chrome (1,263 stars).

### 4.2 DESIGN.md Generator — Figma Plugin (bergside)
- **Released:** April 27, 2026 (v1.0.0).
- **What it does:** Reads local Figma styles and variables (colours, typography, spacing, radius, effects, grids, component families) → generates editable DESIGN.md and SKILL.md.
- **Format:** Based on the open-source TypeUI format.
- **GitHub:** bergside/design-md-figma — open source, MIT.

### 4.3 Design Extractor — Chrome Extension (separate developer)
- **What:** Extracts complete visual design system from any site. Generates AI-ready prompts including a prompt that creates the DESIGN.md file and audits existing code for violations.

### 4.4 figmadesignmd.com
- **What:** Web tool that generates design.md from Figma files, images, PDFs, or links. Powered by Claude AI, runs in-browser.

### 4.5 Layout.design (enterprise)
- **What:** Dual extraction — from Figma files or public website URLs.
- **Features:** 12 integrated MCP tools, Figma Loop (push AI-generated components back into Figma across 3 responsive viewports), Chrome extension, proprietary Figma plugin.
- **Philosophy:** "Designers stay in Figma, developers stay in the terminal, Layout positions itself invisibly between them."
- **Pricing:** Early Access with founding member pricing. CLI and MCP server are open source MIT; Studio is AGPL-3.0.

---

## 5. "Vibe Design" App Builders (Prompt-to-UI Platforms)

These generate full working apps from text prompts. Different from design skill files — they're the end-to-end build tool, not the design constraint layer.

### 5.1 Google Stitch
- **What:** AI-native design tool from Google Labs. Text-to-UI, multi-screen generation (up to 5 screens), infinite canvas, voice canvas, interactive prototyping.
- **Export:** HTML/CSS, Tailwind, Vue.js, Angular, Flutter, SwiftUI (7 frameworks).
- **Design system:** Generates DESIGN.md automatically from any URL. Open-sourced the spec April 2026.
- **Pricing:** Free. 350 monthly generations.
- **Limitation:** Still unstable (Google forum shows "Stitch is unavailable" threads with 10K+ views). Best suited for rapid prototyping, not mission-critical pipelines.
- **Market impact:** Figma stock dropped ~4% after the March 2026 update.

### 5.2 v0 by Vercel (v0.app)
- **What:** UI component generator → rebranded to full-stack web dev tool (January 2026).
- **Strength:** Production-quality React/Next.js code using shadcn/ui and Tailwind CSS. 128K token context.
- **Best for:** Teams already on Next.js who want AI-generated code that drops straight into their stack.
- **Limitation:** Still leans heavily toward UI generation over full-stack.

### 5.3 Lovable
- **What:** Prompt-to-app tool. Frontend + auth + database (Supabase) + Stripe payments, all from natural language.
- **Speed:** Working prototype in ~47 minutes (benchmark tests).
- **Best for:** Non-technical founders who want a live product, not just a prototype.
- **Limitation:** You still need to configure Supabase Auth, RLS policies, and deployment yourself.

### 5.4 Bolt.new
- **What:** Prompt-to-fullstack app builder. React + Node.js, in-browser via StackBlitz.
- **Speed:** Working prototype in ~52 minutes.
- **Supports:** React, Angular, Vue, React Native, Svelte.
- **Best for:** Developers who want framework flexibility and code visibility.

### 5.5 Magic Patterns
- **What:** AI prototype generator for product teams. Canvas-based, multiplayer.
- **Key differentiator:** Import your design system → AI prototyping stays consistent with your existing components. Chrome extension captures UIs from any website.
- **Export:** Production-ready Tailwind/React/Vue code + layered designs to Figma.
- **Best for:** Existing products that need to prototype new features while matching current design systems.

### 5.6 Replit Agent
- **What:** AI agent + IDE + hosted runtime in one tab. 50+ languages.
- **Best for:** Technically curious builders who want to see and understand the code. More IDE than app builder.

### 5.7 Meku.dev
- **What:** AI web app builder generating full React + Tailwind code you fully own.
- **Differentiator:** Production-ready output (not just prototypes). No vendor lock-in.

### 5.8 Builder.io
- **What:** Visual + prompt-driven iteration on a real repo. Every change = a PR.
- **Best for:** Teams that want Lovable-style speed but code ownership from day one.

### 5.9 Mocha (getmocha.com)
- **What:** Built-in database, hosting, and auth with zero configuration. Flat $20/month.
- **Best for:** Non-technical founders who want the whole infrastructure handled.

---

## 6. AI Coding Agents (Where Skills Get Used)

| Agent | Type | Design System Support |
|---|---|---|
| **Claude Code** | CLI, terminal-based | SKILL.md native support, CLAUDE.md, plugins |
| **Claude Design** | Visual, built into Claude | Built-in frontend-design skill, upload screenshots/tokens |
| **Cursor** | IDE (VS Code fork) | .cursor/skills/, .cursorrules |
| **GitHub Copilot** | IDE plugin | DESIGN.md in repo root |
| **OpenAI Codex** | CLI agent | SKILL.md support |
| **Google Stitch** | Visual canvas | DESIGN.md native (invented the format) |
| **Windsurf / Codeium** | IDE | Project directory DESIGN.md |
| **Kiro (AWS)** | IDE | .kiro/steering directory |
| **Cline** | VS Code extension | DESIGN.md in project |

---

## 7. What Reddit Actually Says

**r/ClaudeAI** (most active discussion hub):
- Every Claude Design output looks identical: teal gradients, serif font, blinking status dot, "container soup" of pills and cards.
- TypeUI's design skill post was a top community post. Users actively pulling skills into their workflows.
- 2-3 full prompts can exhaust weekly Pro limits — a real friction point.
- Consensus: design skills are "the floor everyone agrees on" — they won't make you a designer, but they stop you from shipping the default AI aesthetic.

**r/webdesign and r/Frontend:**
- Developers building full prototypes in 30 minutes with Claude Code + design skills.
- Designers publishing workflows for dark mode conversion, accessible component variants, WCAG audits.

**Community sentiment (across Reddit, X, forums):**
- 80% AI adoption among UX researchers in 2025 (Loop11 survey).
- 91% worry about output accuracy and hallucinations.
- "Super-IC" trend: senior designers outputting 3-person-team volume using AI.
- Healthy skepticism: "AI builders are great for first-draft mockups, but still trip over bespoke tweaks and nuanced interaction patterns."

**Security concern (Snyk research):**
- Prompt injection found in 36% of skills tested.
- 1,467 malicious payloads detected across the ecosystem.
- Always review SKILL.md and bundled scripts before installing.

---

## 8. The Recommended Workflow (Emerging Best Practice)

Based on how practitioners are actually working in 2026:

1. **Extract** your design system → Use bergside's Chrome extension or Figma plugin to generate DESIGN.md + SKILL.md from your existing product or a reference site.
2. **Customise** → Edit the generated files. Add your brand tokens, Do/Don't rules, accessibility requirements.
3. **Drop in repo** → Place DESIGN.md at project root, SKILL.md in `.claude/skills/` or `.cursor/skills/`.
4. **Reference in CLAUDE.md** → Point to DESIGN.md so it loads automatically every session.
5. **Build** → Prompt your agent as normal. It follows the design system without you repeating yourself.
6. **Audit** → Use Vercel's Web Interface Guidelines skill to check accessibility and correctness.

**Hybrid workflow for larger teams:**
Use Google Stitch to explore design directions → export to Figma for refinement → use Lovable or Bolt to build the working app → use DESIGN.md to keep AI-generated code consistent throughout.

---

## 9. Key Takeaways for a UX Leader

1. **DESIGN.md is becoming infrastructure.** Google open-sourcing it under Apache 2.0 is the inflection point. It's aiming to be what OpenAPI did for REST APIs — a universal contract between design intent and AI execution.

2. **The "vibe coded" look is a real brand risk.** If your team uses AI coding agents without design constraints, every output will look the same. Design skills are the minimum viable fix.

3. **The extraction toolchain is mature.** You can go from an existing website or Figma file to a working DESIGN.md in under 5 minutes using bergside's tools.

4. **Skills are a security surface.** Snyk found prompt injection in over a third of tested skills. Treat them like any third-party dependency — review before installing.

5. **The "Super-IC" pattern is real.** Senior designers using AI skills + coding agents are shipping at 3x volume. This changes team sizing and hiring conversations.

---

## Next Steps

- **Evaluate fit:** Which of these tools/platforms maps to MyMony's current workflow and stack?
- **Pilot:** Extract DESIGN.md from MyMony's existing product using the Chrome extension or Figma plugin. Test with Claude Code or Cursor.
- **Security review:** Vet any third-party SKILL.md files before installation (Snyk's finding is non-trivial).
- **Team briefing:** Share this landscape with dev leads — the DESIGN.md workflow directly impacts design-to-dev handoff.
