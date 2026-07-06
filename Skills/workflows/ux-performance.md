---
name: ux-performance
type: ux-guideline
category: workflows
platforms: [ui-ux-pro-max-skill]
source: local ~/.claude/skills/ui-ux-pro-max/data/ux-guidelines.csv
license: MIT
url_sources:
  - https://github.com/AnaghaSarmalkar/ui-ux-pro-max
fetched_at: 2026-05-13
status: enriched
---

# UX Guidelines — Performance

8 rules in this category.

## Image Optimization — *High* *(platform: All)*

Large images slow page load

**Do:** Use appropriate size and format (WebP)

**Don't:** Unoptimized full-size images

**Good:**
```
srcset with multiple sizes
```

**Bad:**
```
4000px image for 400px display
```

## Lazy Loading — *Medium* *(platform: All)*

Load content as needed

**Do:** Lazy load below-fold images and content

**Don't:** Load everything upfront

**Good:**
```
loading='lazy'
```

**Bad:**
```
All images eager load
```

## Code Splitting — *Medium* *(platform: Web)*

Large bundles slow initial load

**Do:** Split code by route/feature

**Don't:** Single large bundle

**Good:**
```
dynamic import()
```

**Bad:**
```
All code in main bundle
```

## Caching — *Medium* *(platform: Web)*

Repeat visits should be fast

**Do:** Set appropriate cache headers

**Don't:** No caching strategy

**Good:**
```
Cache-Control headers
```

**Bad:**
```
Every request hits server
```

## Font Loading — *Medium* *(platform: Web)*

Web fonts can block rendering

**Do:** Use font-display swap or optional

**Don't:** Invisible text during font load

**Good:**
```
font-display: swap
```

**Bad:**
```
FOIT (Flash of Invisible Text)
```

## Third Party Scripts — *Medium* *(platform: Web)*

External scripts can block rendering

**Do:** Load non-critical scripts async/defer

**Don't:** Synchronous third-party scripts

**Good:**
```
async or defer attribute
```

**Bad:**
```
<script src='...'> in head
```

## Bundle Size — *Medium* *(platform: Web)*

Large JavaScript slows interaction

**Do:** Monitor and minimize bundle size

**Don't:** Ignore bundle size growth

**Good:**
```
Bundle analyzer
```

**Bad:**
```
No size monitoring
```

## Render Blocking — *Medium* *(platform: Web)*

CSS/JS can block first paint

**Do:** Inline critical CSS defer non-critical

**Don't:** Large blocking CSS files

**Good:**
```
Critical CSS inline
```

**Bad:**
```
All CSS in head
```

