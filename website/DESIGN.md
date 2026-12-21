---
version: alpha
name: 白川総合企画 corporate website
description: Visual system for the 13-page corporate website (templates A–F in the site build plan).
brand: ../BRAND.md
colors:
  primary: "#1F4E8C"
  secondary: "#2F7A55"
  tertiary: "#A35F32"
  on-surface: "#16202B"
  on-surface-muted: "#56616D"
  neutral: "#F4F6F8"
  surface: "#FFFFFF"
  outline: "#D5DCE3"
  primary-container: "#E8EFF8"
  error: "#B42318"
typography:
  display:
    fontFamily: Zen Kaku Gothic New
    fontSize: 2.75rem
    fontWeight: 900
    lineHeight: 1.3
    letterSpacing: 0.02em
  headline-lg:
    fontFamily: Zen Kaku Gothic New
    fontSize: 2rem
    fontWeight: 700
    lineHeight: 1.4
    letterSpacing: 0.02em
  headline-md:
    fontFamily: Zen Kaku Gothic New
    fontSize: 1.25rem
    fontWeight: 700
    lineHeight: 1.5
  policy:
    fontFamily: Zen Kaku Gothic New
    fontSize: 1.75rem
    fontWeight: 700
    lineHeight: 1.3
    letterSpacing: 0.04em
  body-lg:
    fontFamily: Noto Sans JP
    fontSize: 1.125rem
    fontWeight: 400
    lineHeight: 1.9
  body-md:
    fontFamily: Noto Sans JP
    fontSize: 1rem
    fontWeight: 400
    lineHeight: 1.85
  label-en:
    fontFamily: Noto Sans JP
    fontSize: 0.8125rem
    fontWeight: 700
    lineHeight: 1.4
    letterSpacing: 0.12em
  caption:
    fontFamily: Noto Sans JP
    fontSize: 0.8125rem
    fontWeight: 400
    lineHeight: 1.6
  figure:
    fontFamily: Noto Sans JP
    fontSize: 1.5rem
    fontWeight: 700
    lineHeight: 1.2
spacing:
  xs: 4px
  sm: 8px
  md: 16px
  lg: 32px
  xl: 64px
  section: 96px
  measure: 40rem
  container: 75rem
  gutter: 24px
  margin: 20px
rounded:
  none: 0px
  sm: 2px
components:
  button-primary:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.surface}"
    typography: "{typography.headline-md}"
    rounded: "{rounded.sm}"
    padding: 16px
  button-primary-hover:
    backgroundColor: "{colors.on-surface}"
    textColor: "{colors.surface}"
  button-secondary:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.primary}"
    typography: "{typography.headline-md}"
    rounded: "{rounded.sm}"
    padding: 16px
  policy-heading:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.primary}"
    typography: "{typography.policy}"
  label-en:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface-muted}"
    typography: "{typography.label-en}"
  service-accent-build:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.surface}"
    typography: "{typography.label-en}"
  service-accent-enrich:
    backgroundColor: "{colors.secondary}"
    textColor: "{colors.surface}"
    typography: "{typography.label-en}"
  service-accent-support:
    backgroundColor: "{colors.tertiary}"
    textColor: "{colors.surface}"
    typography: "{typography.label-en}"
  case-card:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
    typography: "{typography.body-md}"
    rounded: "{rounded.none}"
    padding: 24px
  case-illustrative-tag:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.on-surface-muted}"
    typography: "{typography.caption}"
  credentials-block:
    backgroundColor: "{colors.neutral}"
    textColor: "{colors.on-surface}"
    typography: "{typography.caption}"
    rounded: "{rounded.none}"
    padding: 24px
  flow-step-number:
    backgroundColor: "{colors.primary-container}"
    textColor: "{colors.primary}"
    typography: "{typography.figure}"
  faq-question:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
    typography: "{typography.headline-md}"
  cta-band:
    backgroundColor: "{colors.primary}"
    textColor: "{colors.surface}"
    typography: "{typography.headline-lg}"
    padding: 64px
  form-field:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.on-surface}"
    typography: "{typography.body-md}"
    rounded: "{rounded.sm}"
    padding: 12px
  form-error:
    backgroundColor: "{colors.surface}"
    textColor: "{colors.error}"
    typography: "{typography.caption}"
  footer:
    backgroundColor: "{colors.on-surface}"
    textColor: "{colors.surface}"
    typography: "{typography.caption}"
    padding: 48px
---

# 白川総合企画 corporate website

## Overview

This design system expresses the [白川総合企画 brand](../BRAND.md) for the
corporate website: 13 pages across six templates (A home, B index, C service
detail ×5, D corporate content, E form, F legal text), as set out in the site
build plan.

The premise is **the drawing set handed over at a first meeting.** The brand's
territory is a careful builder's site-office table. On the website that narrows
to the folder a homeowner takes away: each page is a clean sheet with a title
block, the five services are five sheets in one set, and the company's
credentials (licence numbers, address, representative) are printed where an
inspector would look for them. A visitor should finish a page feeling that they
have been shown the evidence, not given a pitch.

The audience is mainly Tokyo homeowners making the biggest purchase of their
lives, plus businesses and builders. They are skeptical of slogans and glossy
house-maker marketing. So the site is calm and orderly, set in daylight, uses
real photography, and has no animation that performs. The tagline
「建てる、彩る、支える」 organises the colour: each verb's colour marks its own
service area and nothing else.

Status: the colours and typefaces are mirrored from BRAND.md, where they are
still **proposed, pending client approval**. If the client's existing brand
colours replace them, this file's palette must be redone from the new values.

## Colors

A white sheet, one structural blue, and two verb colours kept to their own
service areas.

| Role | Brand color | Value | Origin |
|---|---|---|---|
| `primary` | Structural Blue (proposed mandatory) | `#1F4E8C` | Mirrored |
| `secondary` | Planted Green (proposed optional) | `#2F7A55` | Mirrored |
| `tertiary` | Earth (proposed optional) | `#A35F32` | Mirrored |
| `on-surface` | none | `#16202B` | Derived from Structural Blue, darkened toward ink |
| `on-surface-muted` | none | `#56616D` | Derived from `on-surface` |
| `neutral` | none | `#F4F6F8` | Derived: cool paper tint |
| `surface` | none | `#FFFFFF` | Derived |
| `outline` | none | `#D5DCE3` | Derived: drawing-sheet rule |
| `primary-container` | none | `#E8EFF8` | Derived from Structural Blue |
| `error` | none | `#B42318` | Derived: form validation only |

- **Primary, Structural Blue (#1F4E8C):** the company's colour. Headline accents,
  links, the primary button, the CTA band, the 「A < B」 policy heading, and the
  accent of the 建てる service pages (建築・土木, 測量・地質調査).
- **Secondary, Planted Green (#2F7A55):** the accent of the 彩る service pages
  (造園・外構, 建築資材・住宅関連商品販売) only: their service tag, step numbers and
  section rules. Never used on corporate pages.
- **Tertiary, Earth (#A35F32):** the accent of the 支える service page
  (保険代理店) and of after-sales content only. Never used on corporate pages.
- **On-surface (#16202B):** all body text and headings. The footer ground.
- **On-surface-muted (#56616D):** English secondary labels, captions, metadata.
- **Neutral (#F4F6F8):** alternate section ground, the credentials block and the
  illustrative-case tag.
- **Surface (#FFFFFF):** the page. White is the sheet.
- **Outline (#D5DCE3):** 1px rules between sections and around form fields, like
  the frame lines of a drawing sheet.
- **Primary-container (#E8EFF8):** the ground of flow-step numbers.
- **Error (#B42318):** form error text and the invalid field border. Nothing
  else.

Contrast on declared pairs (WCAG 2.x ratio, computed): `surface` text on
`primary` 8.31:1; on `secondary` 5.20:1; on `tertiary` 4.95:1; on `on-surface`
16.46:1. `on-surface-muted` on `surface` 6.31:1 and on `neutral` 5.83:1;
`primary` on `primary-container` 7.18:1; `error` on `surface` 6.57:1;
`on-surface` on `neutral` 15.20:1. All pass AA for body text. White on Earth is
the tightest pair at 4.95:1, so keep Earth fills to labels and buttons, never
long passages.

## Typography

Zen Kaku Gothic New carries the company's voice in headings and catch copy.
Noto Sans JP carries everything people read at length. Both cover the Latin
alphabet, so English labels need no third family.

- **Display:** the main-visual catch copy, once per page. On the home page this
  is 「建てる、彩る、支える」.
- **Headline lg / md:** section and subsection headings. Japanese headings keep a
  slightly open 0.02em tracking for clarity at weight.
- **Policy:** the manuscript's 「A < B」 heading on service pages (Build < Create,
  Data < Trust). Set in Latin with the 「<」 in `primary`, the two words in
  `on-surface`. One per service page.
- **Body lg:** the lede under a page heading.
- **Body md:** all running text, at 1.85 line height for Japanese. 16px is the
  floor.
- **Label en:** the manuscript's English secondary labels (Our Policy, Project
  Work, Service Flow…), uppercase, tracked, in `on-surface-muted`, always
  directly above the Japanese heading they translate.
- **Caption:** photo captions, credentials, form help text, legal text.
- **Figure:** step numbers, price-guide figures and licence numbers. Tabular
  figures.

## Layout

A 12-column grid in a 75rem (1200px) container with 24px gutters and a 20px
page margin on phones. Running text never exceeds the 40rem measure, about 35–40
full-width characters per line, as the site plan specifies.

Template structure follows the site plan:
- **A Home:** main visual, Who We Are, five service cards, company links,
  recruit and contact bands.
- **B Index:** page heading, lede, linked cards with a short summary.
- **C Service detail:** main visual and catch copy; breadcrumb with a sticky
  in-page nav (Policy / Menu / Works / Flow / Q&A); Our Policy; Service Concept;
  Members With a Mission; service menu (6–7 cards); fields and use cases as a
  tag list; Project Work (CASE 01–03); Service Flow (6–7 steps); Q&A (6
  accordions); Expert Voice (2 quotes); related services; CTA band.
- **D Corporate content:** page heading, text sections, key-value tables, then
  the signature or entry band.
- **E Form:** one calm column at the 40rem measure.
- **F Legal text:** numbered articles at the measure, revision date at the top.

Sections are separated by 96px of space (64px on phones). Alternate sections may
take the `neutral` ground to separate long service pages. Below 600px every
multi-column row stacks in reading order.

Logo placement: the lockup sits top left in the header. The header also holds
the phone number, as text that can be read and copied, and the お問合せ button.
**No symbol is approved yet**, so build the header with the wordmark
「白川総合企画」 only, leaving room on the left for a symbol of up to header height.
The favicon is the approved symbol; until then, use the wordmark's first
character on `primary`.

## Elevation & Depth

Flat. Pages are sheets and sheets do not float. Hierarchy comes from space, the
1px `outline` rule and the `neutral` section ground.

The only layered element is the sticky in-page nav on service pages. It takes a
1px `outline` bottom rule when stuck, never a shadow.

## Shapes

Square, like a drawing sheet. Images, cards, section grounds, the credentials
block and the CTA band all have 0px corners.

Buttons and form fields take a 2px radius (`rounded.sm`). It is barely visible,
and it marks them as things to press or fill in rather than parts of the sheet.
Nothing is fully rounded except the circular flow-step number.

## Components

- **Button primary:** `primary` ground, white text, 2px corners, 16px padding,
  44px minimum height. Hover darkens to `on-surface`. Focus shows a 3px
  `primary` outline offset by 2px.
- **Button secondary:** white ground, `primary` text and 1.5px `primary` border.
  For the second action in a pair (for example 電話で相談 next to フォームで相談).
- **Policy heading:** the 「A < B」 line at `policy` size above the Japanese policy
  text, with a 1px `outline` rule beneath, spanning the measure.
- **Label en:** the small English label above a Japanese heading. Never alone,
  never larger than the Japanese.
- **Service accent:** a small square tag carrying the service name in its verb
  colour (`service-accent-build`, `-enrich`, `-support`). It appears on the
  service card, the service page heading and that page's flow-step numbers.
  One verb colour per page.
- **Case card:** photo (4:3, real project or labelled), CASE number in `figure`,
  title, three facts (type, area, period). **If the case is not confirmed as a
  real project, the `case-illustrative-tag` 「事例イメージ」 is mandatory** and sits
  over the photo's top-left corner.
- **Credentials block:** `neutral` ground listing 建設業許可, 建築士事務所登録 and
  保険代理店 registration with their numbers, plus the address and representative.
  It appears in 会社概要, in the footer (condensed) and on every service page
  above the CTA band. Use labelled placeholders such as 「許可番号:確認中」 until
  the client confirms the numbers; never leave a blank.
- **Flow step:** circular number on `primary-container` (or the page's verb
  colour at 12% tint), step title, two lines of text, optional photo.
- **FAQ question:** a real `<button>` with `aria-expanded`, `headline-md` text,
  and a plus/minus icon in `primary`. Answers in `body-md`. Price answers carry a
  `caption` line with 税込/税別 and the date the guide applies.
- **Expert voice:** face photo only with written consent, otherwise a line
  illustration. Initials and role in `caption`. Never styled as a testimonial
  with stars or quotation-mark graphics.
- **CTA band:** full-width `primary` ground. Phone number in `figure` size as
  selectable text, office hours beneath, and the form button in white
  (secondary style on dark). The enquiry type is preset from the page it sits
  on.
- **Form field:** white ground, 1px `outline` border, 2px corners, 12px padding,
  16px text, visible label above, required mark on the same line as the label.
  On error the border and the message turn `error`; the message says what to fix.
- **Footer:** `on-surface` ground, white text. It holds the wordmark, the
  condensed credentials, address, phone number as text, sitemap links and the
  privacy policy.

Iconography: a 1.5px stroke line set drawn on a 24px grid, square ends, in the
vocabulary of a drawing set (north arrow, level, plan, document). No filled or
emoji-style icons.

Imagery treatment: real photographs in natural light, uncropped faces, no
colour overlays or duotones. Stock only in the abstract slots the plan allows
(main-visual collage, flow images), and never presented as a company project.

## Do's and Don'ts

- **Do** put the evidence beside the claim: a licence number next to the
  service it permits, a dated price guide next to the price.
- **Do** keep each verb colour on its own service pages. A 造園 page is green; the
  company overview is blue.
- **Do** show the phone number as text everywhere it appears, so it can be read
  and copied.
- **Do** label every unconfirmed case study 「事例イメージ」.
- **Do** set every Japanese heading with its English label above, as the
  manuscript does, and never the other way round.
- **Don't** use green or earth on corporate pages, or two verb colours on one
  service page.
- **Don't** add shadows, gradients, glass, parallax or decorative animation. One
  fade-in on the main visual at most, and none under `prefers-reduced-motion`.
- **Don't** use stock families with keys, handshakes, umbrellas or disaster
  imagery anywhere on the site, including the insurance page.
- **Don't** put long text on Earth. At 4.95:1 it passes, but only just.
- **Don't** add badges such as No.1 or 地域最安, or decorative seals, ribbons or
  rankings.
- **Don't** round image or card corners.
- **Don't** add a dark mode until a brand colour review covers it.
