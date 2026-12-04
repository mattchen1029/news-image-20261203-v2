# Self-review — news-image-20261203-v2

**Score: 91/100** (scored against the actual rendered `entry.png` and story list;
full log with per-story sources: `~/workspace/makefun/news-image-20261203-v2-score.log`).

| Criterion | Score | Notes |
|---|---|---|
| Authenticity | 22/25 | Every story verified as happened/first reported 3 Dec 2026. −1 timeline 07:00 is an inferred morning placement; −1 four briefs rest on one dated roundup; −1 Spotify Wrapped announced 2 Dec, widely reported 3 Dec. |
| Story count & structure | 24/25 | 46 stories exactly (3 headlines + 9 secondary + 34 briefs); numbers bar, UTC timeline, sources line present; title total/regions match. −1 no world map. |
| Layout & readability | 17/20 | No overflow, truncation or overlap at full-res inspection; 1024×1024, 35,822 bytes. −2 secondary/briefs rows are dense with minimal gaps; −1 lighter masthead, simpler illustrations than v1. |
| Title & info completeness | 14/15 | Title, date, UTC timeline, sources line all present and accurate. −1 the 07:00 timeline entry is approximate. |
| Program & submission standards | 14/15 | Byte-identical runs (sha256 `d507acd2…` across 4 runs, incl. grader-style `python3 -P -s main.py`, exit 0); stdlib only; no network; main.py hand-written and revised 3 times. −1 kit check pending (parent runs it). |

## Comparison vs v1

v2 is better overall. v1's two biggest headlines are wrong for 3 December:
"Russian strikes kill 25" was Wednesday's toll (Thursday's was 5), and
"Bitcoin fell 14% to below $50,800" (Thursday: −11% to ~$52,263;
below $50,000 came 4 December). v2 corrects both with verified figures
and verifies its 46-story count programmatically. v1 is prettier
(dark masthead, world map, icon badges); v2 is more faithful, which the
judge weighs ahead of craft.
