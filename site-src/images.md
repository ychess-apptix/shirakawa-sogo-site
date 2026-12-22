# Image list: illustrations and real photos

The site has 57 image slots. Reusing images brings them down to **27 illustrations** (generated) and **10 real photos** (shoot), plus one map.

Status 2026-12-21: all 27 illustrations made in ChatGPT and wired in (Gemini was tried side by side on the first four and lost each time on line quality and palette; kept in raw/ as *-gemini.png). The service list page also gets **L-all**, the five leads in one row, built by make.py. `contact-sheet.jpg` shows the whole set.

Rules (BRAND.md / DESIGN.md):
- An illustration explains a mechanism or stands in for an example project (事例イメージ).
- Anything that proves the company is real (people, office, representative, confirmed projects) is a **real photo**. It is never generated, because a generated photo of "our office" or "our staff" would be a fabricated record.
- No characters, mascots, smiling families with keys, handshakes, umbrellas or disaster scenes. Small figures only, faceless.

## Illustration style (CI)

Flat isometric illustration in the style of an architect's drawing set. Thin clean navy linework (#223a70). Flat fills in indigo #165e83, pale indigo #8aafc1, pale blue-grey #e8eff8 and off-white #fffffc. Green #2f7a55 only for plants and earth-brown #a35f32 only for soil, timber and wood. The object sits on a light blueprint grid with generous empty space, in soft even daylight with a soft, subtle shadow. It matches the front page's 3D house and line drawings. The image has no text, letters or logos.

Aspect ratios: leads 16:9 (subject kept in the middle band so the 21:8 page frame and 4:3 cards both crop well). Policy and flow images are 4:5. Cases are 4:3.

## Illustrations (generated)

| ID | Subject | Used in (reuse) |
|---|---|---|
| **L-survey** | A plot of land on a cut-away block showing soil strata. A survey instrument on a tripod, boundary stakes and two boring cores. | Survey service lead · service list row · 事業部 block · service list collage |
| **L-construction** | A two-storey timber house half built: frame on one side, finished walls on the other, a rolled drawing and level beside it | Construction lead · service list row · 事業部 block · collage |
| **L-landscape** | The finished house with a planted front garden, approach path, low fence and a symbol tree | Landscape lead · service list row · 事業部 block · collage |
| **L-products** | Building materials and home fittings laid out like a site-office table: timber, tiles, a kitchen unit, a water heater, a lamp, a chair | Products lead · service list row · 事業部 block · collage |
| **L-insurance** | The house with a policy folder and a repair toolbox beside it, roof lightly outlined to show cover (no umbrella, no disaster) | Insurance lead · service list row · 事業部 block · collage |
| **P-construction** | "Build < Create": a bare frame becoming a lived-in home with a window lit and a table inside | Construction policy |
| **P-landscape** | "Exterior < Landscape": the house, its garden and the street read as one scene, with a tree's growth over years shown as faint outlines | Landscape policy |
| **P-survey** | "Data < Trust": a soil core and a survey drawing turning into a foundation plan | Survey policy |
| **P-products** | "Sell < Select": hands-free close-up of materials sorted on a table, a few chosen and marked | Products policy |
| **P-insurance** | "Insurance < Assurance": the house with its building record linked to an insurance file | Insurance policy |
| **F-construction** | Seven steps as a path around a house plot: consult, site visit, plan, contract, build, inspect, after-care | Construction flow |
| **F-landscape** | Steps from an empty yard to a grown garden | Landscape flow |
| **F-survey** | Steps from site to report to foundation drawing | Survey flow |
| **F-products** | Steps from catalogue to delivery truck to installed fitting | Products flow |
| **F-insurance** | Steps from consultation table to policy file to repair after a claim | Insurance flow |
| **C-house** | A new two-storey timber house with its exterior and garden complete | Construction CASE 01 · Landscape CASE 01 · Insurance CASE 01 |
| **C-shop** | A small restaurant interior after renovation | Construction CASE 02 |
| **C-roof** | A detached house with scaffolding, roof and wall being repaired and repainted | Construction CASE 03 · Insurance CASE 02 |
| **C-garden-old** | A traditional Japanese garden reworked to low maintenance: kept stones and an old tree, a clear path, gravel | Landscape CASE 02 |
| **C-office-green** | A small office building with planting and a gardener's tools | Landscape CASE 03 |
| **C-slope** | A sloped plot with a survey instrument and cut-and-fill lines | Survey CASE 01 |
| **C-desk** | A map, land-history notes and a report on a desk | Survey CASE 02 |
| **C-wall** | An old retaining wall with levels and soil behind it | Survey CASE 03 |
| **C-interior** | A new home interior: kitchen, furniture, curtains, lights | Products CASE 01 |
| **C-supply** | Stacked timber and boxed materials loaded for a builder | Products CASE 02 |
| **C-kitchen** | A kitchen, water heater and toilet being replaced | Products CASE 03 |
| **C-review** | Two policy files and a family's papers on a table, being sorted | Insurance CASE 03 |

The front page keeps its own line drawings for its three cases.

## Real photos (shoot list, never generated)

| ID | Subject | Used in (reuse) |
|---|---|---|
| R-office | Head office building and entrance, Azabudai | 企業情報 lead · 会社概要 lead · 会社概要 card |
| R-team | Group photo of the team | 事業部 lead · 事業部 card |
| R-rep | Portrait of Representative Director 関根 弘貴 | トップメッセージ · its card |
| R-mem-construction | Construction staff on a site | Construction Members · 採用 Why Shirakawa |
| R-mem-landscape | Landscape staff planting | Landscape Members |
| R-mem-survey | Survey staff with instrument | Survey Members |
| R-mem-products | Staff checking materials | Products Members |
| R-mem-insurance | Insurance staff at a consultation table (customer from behind) | Insurance Members |
| R-recruit | Staff at work, office or site | 採用 lead |
| R-benefit | Training or team moment | 採用 Benefit |

Map: a static map image of the Azabudai address, from a map service, for 会社概要 access.


## Stand-in photos (R-*), December 2026

Nine photoreal stand-ins fill the photo slots until the real shoot. Each was generated in both Gemini and ChatGPT
with the same prompt (`PHOTO` in `images/prompts.py`). Every candidate is kept in `images/raw-photo/`; the chosen one is copied to `images/raw/`.

| Photo | Used in | Chosen from | Why |
|---|---|---|---|
| R-office | 企業情報 lead and card, 会社概要 lead | Gemini | Calm wall and floor at lower right for the title block |
| R-team | 事業部 lead, 企業情報 card | Gemini | More space around the hands |
| R-recruit | 採用情報 lead | Gemini | Open ground at lower right |
| R-mem-construction | Construction Members, 採用 Why | Gemini | Smaller subject, more breathing room |
| R-mem-survey | Survey Members | Gemini | Same |
| R-benefit | 採用 benefits | Gemini | More bench around the hands |
| R-mem-landscape | Landscape Members | ChatGPT | Cleaner composition with the path |
| R-mem-products | Products Members | ChatGPT | Cleaner shelves |
| R-mem-insurance | Insurance Members | ChatGPT | Back of head only; Gemini showed part of a face |

Tuning after the first test: "the subject fills about a third of the frame" was added, because ChatGPT framed too tightly.
Every photo carries the 写真はイメージ label. No logo is painted in (no mark is approved yet).
Not generated on purpose: the representative's portrait and the map. They stay as placeholders.
Replace each stand-in with a real photo as soon as one exists.

## Marketability review (22 Dec 2026): service leads become photos

The lead image is the first thing a visitor sees on each service page, and it is reused on the service list rows, the 事業部 blocks and the service-list strip. A drawing there reads as "concept"; a photo of a finished house, garden or showroom reads as "this company does real work". So the five leads switched to photoreal stand-ins, labelled 写真はイメージ like the other R-* photos.

| Id | Subject (places and things only, no people) | Pick |
|---|---|---|
| R-lead-survey | Levelled plot, blue-topped boundary stakes, string line, total station, early morning | ChatGPT |
| R-lead-construction | Finished two-storey timber house from the street, gabled metal roof, cedar cladding | ChatGPT |
| R-lead-landscape | Stepping-stone approach through gravel, Japanese maple, slat fence, late-afternoon light | ChatGPT |
| R-lead-products | Materials showroom: timber stacks, tile and flooring samples, white kitchen, swatch table | ChatGPT |
| R-lead-insurance | Family house after rain, warm window, wet paving, early evening | ChatGPT |
| R-lead-all | The five leads as tall slices in life order (made by make.py, not generated) | — |

Same prompt to both tools (`PHOTO` in prompts.py). ChatGPT won all five: brighter, finished and inviting, with the lower right calm for the title block. Gemini's were overcast, with power lines and clutter, and added a person to the house shot despite "no people". All candidates are in raw-photo/ (Gemini's survey, showroom and insurance were judged on screen and not downloaded).

**Kept as drawings on purpose:**
- **Cases (C-*)**: a photoreal invented project would look like real past work (景品表示法 risk). They stay 事例イメージ drawings until real project photos arrive.
- **Policy (P-*) and flow (F-*)**: they explain an idea or a sequence, which a drawing does better.
- **Expert Voice line art and the 3D front page**: part of the brand's drawing-set language.

The L-* drawings stay in raw/ and web/; `lead()` in build.py falls back to them if a photo is removed. Replace each R-lead with a real site photo when one exists.
