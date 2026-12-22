# Learnings — thoven-art

Running log of what went wrong in real use and what changed. **Read before editing SKILL.md.**
New entries on top. Each one: what happened, why, what changed.

---

## 2026-12-03 — Shipped art is WebP or AVIF and loads with its surface

> reflect · 2026-12-03 · 34b5a095 · skill-gap · applied · seen 1

**What happened.** The Create account popup shipped 1024px PNGs through CSS `url()`, cached `max-age=0` and loaded on every page: 2.35 MB, and 37.3 s to draw on Andres's phone. The hero image had needed a hand converter before (`scripts/convert-hero-to-webp.mjs`).
**Why.** Step 5 copies the library file into place and says nothing about the shipped copy's format, size or loading.
**What changed.** A new Pitfalls section: each placed raster ships as WebP or AVIF at 2x its drawn size and loads when its surface opens.

## 2026-12-03 — Scene art behind text uses light design-system tints

> reflect · 2026-12-03 · 34b5a095 · correction · applied · seen 1

**What happened.** On 12-02 at 04:20 Andres said "default to no color for amber to be more than 500 and use mostly light sky light amber… our warm grays instead of the browns". The held write was lost at a compaction, so the rule never reached the library.
**Why.** INDEX.md's line "illustration keeps the art palette" covered every picture, including scatter art behind text, where the browns and fall oranges read heavy.
**What changed.** Andres ruled 2026-12-02: scene and scatter art behind text uses light design-system tints (amber 500 or lighter, sky, emerald 50 to 200, lavender, rose, warm greys), with no browns, fall oranges or navy; objects keep the art palette, and frames stay as AL3 says. The rule lives in `design/art/INDEX.md` (frontend change); step 3 points at it.

## 2026-11-30 — The budget, three-piece trial and check_index held

> reflect · 2026-11-30 · 8b889f9b · success · applied · seen 1

**What happened.** agent-astamp-bank (under 8b889f9b, 2026-11-24): "All 10 drawings passed on their first Quiver call (10 of the 16-call budget). check_index exits 0." The cairn redo cost one call, 11 of 16. Andres's feedback was about the copy and wanting more creativity, not the pipeline.
**Why.** Steps 3 to 5 (stated budget, three-piece trial, one Quiver call at a time, judging beside the family, `check_index`) were followed as written.
**What changed.** Nothing; keep steps 3 to 5 as written.

## 2026-10-26 · Homepage sections asset kit (THV-1455, THV-1468)

> reflect · 2026-10-26 · 95c4b104 · broken-rule · applied · seen 2

- **The description now fires when art is planned.** 2026-10-31, 95c4b104: the kit was scheduled before the skill loaded. Planning, listing, or scheduling art loads it, and `design/art/INDEX.md` is read first.
- **Generated before reusing.** The first kit planned twelve new icons while the passport marks
  already covered three (metronome, headphones, bolt). Andres: "Why did you create the assets when we
  had some from the original stickers and stuff." Step 2 now maps every need to a library row first.
- **References were too narrow.** Quiver got only the six instruments, so its icons came out flatter
  than the passport marks. Step 3 now names instruments, passport marks and stickers together.
- **Frames in the wrong palette, twice.** Pale tints read as washed out; the darker art palette
  "doesn't really look good". Frames are UI and take the design-system 100 and 200 fills (AL3).
- **Frame as object.** A full-width tuner band was "way too much of an object". Step 3 and step 4 keep
  a frame to a small accent on a plain box.
- **Parallel Quiver calls errored** (4 of 9). Step 3 runs them one at a time.
- **Photo shape.** Image-to-image ignores `aspect_ratio` and follows the first reference's shape.
