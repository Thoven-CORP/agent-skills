# Anchor file template

A pinned `★ Design Reference` is appended to `docs/superpowers/anchors/<feature-slug>-anchors.md` in the frontend, one `## Anchor:` section per pin, never overwriting earlier ones. Its image goes to `docs/superpowers/anchors/img/<feature-slug>/<screen-id>.png`. A design reads the whole file, and each anchor seeds one variant.

```markdown
# Design Anchors — <feature-slug>

## Anchor: <app-name> — <screen-or-flow-name>

**Pinned:** YYYY-MM-DD
**Source:** Mobbin · app=<name> · screen=<id> · flow=<name>
**URL:** <mobbin-url>
**Image:** ./img/<feature-slug>/<screen-id>.png
**Why this resonates:** <one line from Andres, asked at pin time>

### Colors observed
- #hex / #hex / #hex

### Pattern observed
- <bullet>

### Brand verdict — ✅ / ⚠️ / ❌
- ✅ <what matches Thoven>
- ⚠️ <what needs transformation>
- ❌ <what conflicts and must be replaced>

### Thoven transformation
- <color, typography and animation swaps; what to keep, what to drop>
```
